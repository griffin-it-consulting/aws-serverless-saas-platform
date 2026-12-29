"""Prove that one tenant cannot reach another tenant's data. Runs offline."""
import json
import sys
import unittest
from pathlib import Path
from unittest import mock

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent / "app")]

import handler  # noqa: E402
from fake_aws import AccessDenied, FakeDynamoDB  # noqa: E402

ANA, BRUNO = "sub-ana", "sub-bruno"


class IsolationTests(unittest.TestCase):
    def setUp(self):
        self.items = {}
        for subject, tenant, active in ((ANA, "acme", True), (BRUNO, "globex", True), (ANA, "closed", False)):
            key = (f"USER#{subject}", f"TENANT#{tenant}")
            self.items[key] = {"PK": {"S": key[0]}, "SK": {"S": key[1]}, "active": {"BOOL": active}}
        self.directory = FakeDynamoDB(self.items, lambda pk: pk.startswith("USER#"), {"GetItem"})
        self.sessions = []

    def data_for(self, tenant):
        # Same rule as the IAM policy: LeadingKeys must equal TENANT#<session tag>.
        client = FakeDynamoDB(self.items, lambda pk: pk == f"TENANT#{tenant}", {"GetItem", "PutItem", "Query"})
        self.sessions.append((tenant, client))
        return client

    def call(self, subject, tenant, method="GET", resource=None, body=None):
        route = "/tenants/{tenant_id}/resources" + ("/{resource_id}" if resource else "")
        path = {"tenant_id": tenant, **({"resource_id": resource} if resource else {})}
        event = {"routeKey": f"{method} {route}", "pathParameters": path,
                 "requestContext": {"authorizer": {"jwt": {"claims": {"sub": subject}}}} if subject else {}}
        if body is not None:
            event["body"] = body if isinstance(body, str) else json.dumps(body)
        result = handler.handle(event, self.directory, self.data_for, "table")
        return result["statusCode"], json.loads(result["body"])

    def create(self, subject, tenant, name):
        status, body = self.call(subject, tenant, "POST", body={"name": name})
        self.assertEqual(status, 201)
        return body["id"]

    def test_each_tenant_sees_only_its_own_resources(self):
        first, second = self.create(ANA, "acme", "Plan A"), self.create(BRUNO, "globex", "Plan B")
        self.assertEqual(self.call(ANA, "acme")[1]["items"], [{"id": first, "name": "Plan A"}])
        self.assertEqual(self.call(BRUNO, "globex")[1]["items"], [{"id": second, "name": "Plan B"}])
        self.assertEqual(self.call(ANA, "acme", resource=first), (200, {"id": first, "name": "Plan A"}))

    def test_a_user_cannot_act_for_another_tenant(self):
        foreign = self.create(BRUNO, "globex", "Private")
        before, self.sessions = dict(self.items), []
        attempts = [self.call(ANA, "globex"), self.call(ANA, "globex", resource=foreign),
                    self.call(ANA, "globex", "POST", body={"name": "Intruder"}), self.call(ANA, "missing")]
        self.assertEqual(attempts, [(403, {"error": "forbidden"})] * 4)
        self.assertEqual(self.items, before)
        self.assertEqual(self.sessions, [], "No data credentials may be issued")

    def test_a_foreign_id_inside_the_own_tenant_is_not_found(self):
        foreign = self.create(BRUNO, "globex", "Private")
        self.assertEqual(self.call(ANA, "acme", resource=foreign), (404, {"error": "not_found"}))

    def test_second_layer_blocks_if_the_membership_check_fails_open(self):
        self.create(BRUNO, "globex", "Private")
        real = self.data_for
        self.data_for = lambda _tenant: real("acme")
        with mock.patch.object(handler, "member", return_value=True), self.assertRaises(AccessDenied):
            self.call(ANA, "globex")

    def test_inactive_membership_and_missing_identity_are_rejected(self):
        self.assertEqual(self.call(ANA, "closed")[0], 403)
        self.assertEqual(self.call(None, "acme")[0], 401)

    def test_the_client_cannot_choose_the_tenant_in_the_body(self):
        for body in ({"name": "x", "tenant_id": "globex"}, {"name": "x", "PK": "TENANT#globex"},
                     {"name": " "}, {"name": 1}, [], "{", "x" * 5000, {"name": "x" * 121}):
            with self.subTest(body=str(body)[:40]):
                self.assertEqual(self.call(ANA, "acme", "POST", body=body)[0], 400)

    def test_key_injection_in_the_path_is_rejected(self):
        for tenant in ("acme#", "globex\n", "", "ACME", "../globex", "TENANT#globex"):
            with self.subTest(tenant=tenant):
                self.assertEqual(self.call(ANA, tenant)[0], 403)
        self.assertEqual(self.call(ANA, "acme", resource="RESOURCE#1")[0], 404)
        self.assertEqual(self.call(ANA, "acme", "DELETE")[0], 405)

    def test_data_credentials_carry_the_authorized_tenant(self):
        boto3 = mock.MagicMock()
        boto3.client.return_value.assume_role.return_value = {
            "Credentials": {"AccessKeyId": "a", "SecretAccessKey": "b", "SessionToken": "c"}}
        with mock.patch.dict(sys.modules, boto3=boto3), mock.patch.dict("os.environ", DATA_ROLE_ARN="role"):
            handler.tenant_client("acme")
        self.assertEqual(boto3.client.return_value.assume_role.call_args.kwargs["Tags"],
                         [{"Key": "tenant_id", "Value": "acme"}])


if __name__ == "__main__":
    unittest.main()
