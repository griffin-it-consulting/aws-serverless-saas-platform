"""In-memory DynamoDB that enforces the partition allowed to each role. It does not replace IAM."""


class AccessDenied(Exception):
    pass


class FakeDynamoDB:
    def __init__(self, items, allowed, actions):
        self.items, self.allowed, self.actions, self.calls = items, allowed, actions, []

    def check(self, action, partition):
        self.calls.append((action, partition))
        if action not in self.actions or not self.allowed(partition):
            raise AccessDenied(f"{action} on {partition}")

    def get_item(self, *, TableName, Key, ConsistentRead):
        self.check("GetItem", Key["PK"]["S"])
        item = self.items.get((Key["PK"]["S"], Key["SK"]["S"]))
        return {"Item": item} if item else {}

    def put_item(self, *, TableName, Item, ConditionExpression):
        self.check("PutItem", Item["PK"]["S"])
        self.items[Item["PK"]["S"], Item["SK"]["S"]] = Item

    def query(self, *, TableName, Limit, KeyConditionExpression, ExpressionAttributeValues):
        assert KeyConditionExpression == "PK = :p AND begins_with(SK, :r)"
        partition, prefix = (ExpressionAttributeValues[key]["S"] for key in (":p", ":r"))
        self.check("Query", partition)
        found = [item for (pk, sk), item in sorted(self.items.items()) if pk == partition and sk.startswith(prefix)]
        return {"Items": found[:Limit], **({"LastEvaluatedKey": {}} if len(found) > Limit else {})}
