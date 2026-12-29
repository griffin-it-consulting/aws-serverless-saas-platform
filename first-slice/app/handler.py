"""Tenant-scoped resources API: API Gateway (JWT) -> Lambda -> DynamoDB.

Isolation has two independent layers:
1. The membership read decides whether this user may act for the tenant in the path.
2. Data is read with credentials tagged with that tenant. IAM limits them to its partition.
"""
import json
import os
import re
import uuid

TENANT = re.compile(r"[a-z0-9][a-z0-9-]{2,62}")
RESOURCE = re.compile(r"[0-9a-f]{32}")
MAX_BODY, MAX_NAME, PAGE = 4096, 120, 50


class Reject(Exception):
    def __init__(self, status, code):
        super().__init__(code)
        self.status, self.code = status, code


def reply(status, body):
    return {"statusCode": status, "headers": {"content-type": "application/json", "cache-control": "no-store"},
            "body": json.dumps(body)}


def member(directory, table, subject, tenant):
    """Reads only the caller's own partition. The answer never comes from the token or the body."""
    item = directory.get_item(TableName=table, ConsistentRead=True,
                              Key={"PK": {"S": f"USER#{subject}"}, "SK": {"S": f"TENANT#{tenant}"}}).get("Item", {})
    return item.get("active", {}).get("BOOL") is True


def public(item):
    return {"id": item["SK"]["S"].removeprefix("RESOURCE#"), "name": item["name"]["S"]}


def parse_name(event):
    raw = event.get("body") or ""
    if event.get("isBase64Encoded") or len(raw) > MAX_BODY:
        raise Reject(400, "invalid_body")
    try:
        body = json.loads(raw)
    except ValueError:
        raise Reject(400, "invalid_body") from None
    # Unknown fields are refused: a client cannot send its own tenant_id.
    if not isinstance(body, dict) or set(body) != {"name"} or not isinstance(body["name"], str):
        raise Reject(400, "invalid_body")
    name = body["name"].strip()
    if not 1 <= len(name) <= MAX_NAME:
        raise Reject(400, "invalid_name")
    return name


def handle(event, directory, data_for, table):
    try:
        subject = event["requestContext"]["authorizer"]["jwt"]["claims"]["sub"]
    except (KeyError, TypeError):
        return reply(401, {"error": "unauthenticated"})
    try:
        path = event.get("pathParameters") or {}
        tenant, resource = path.get("tenant_id", ""), path.get("resource_id")
        # Unknown tenant and foreign tenant give the same answer, so tenants cannot be enumerated.
        if not TENANT.fullmatch(tenant) or not member(directory, table, subject, tenant):
            raise Reject(403, "forbidden")
        partition, route = {"S": f"TENANT#{tenant}"}, event.get("routeKey", "").split(" ")[0]
        if route == "POST" and resource is None:
            item = {"PK": partition, "SK": {"S": f"RESOURCE#{uuid.uuid4().hex}"}, "name": {"S": parse_name(event)}}
            data_for(tenant).put_item(TableName=table, Item=item, ConditionExpression="attribute_not_exists(PK)")
            return reply(201, public(item))
        if route == "GET" and resource is None:
            found = data_for(tenant).query(
                TableName=table, Limit=PAGE, KeyConditionExpression="PK = :p AND begins_with(SK, :r)",
                ExpressionAttributeValues={":p": partition, ":r": {"S": "RESOURCE#"}})
            return reply(200, {"items": [public(item) for item in found["Items"]],
                               "truncated": "LastEvaluatedKey" in found})
        if route == "GET":
            if not RESOURCE.fullmatch(resource):
                raise Reject(404, "not_found")
            item = data_for(tenant).get_item(TableName=table, ConsistentRead=True,
                                             Key={"PK": partition, "SK": {"S": f"RESOURCE#{resource}"}}).get("Item")
            if not item:
                raise Reject(404, "not_found")
            return reply(200, public(item))
        raise Reject(405, "method_not_allowed")
    except Reject as error:
        return reply(error.status, {"error": error.code})


def tenant_client(tenant):
    """DynamoDB client whose session carries the tenant tag that IAM compares with the partition key."""
    import boto3
    session = boto3.client("sts").assume_role(
        RoleArn=os.environ["DATA_ROLE_ARN"], RoleSessionName="tenant-data", DurationSeconds=900,
        Tags=[{"Key": "tenant_id", "Value": tenant}])["Credentials"]
    return boto3.client("dynamodb", aws_access_key_id=session["AccessKeyId"],
                        aws_secret_access_key=session["SecretAccessKey"], aws_session_token=session["SessionToken"])


def lambda_handler(event, _context):
    import boto3
    return handle(event, boto3.client("dynamodb"), tenant_client, os.environ["TABLE_NAME"])
