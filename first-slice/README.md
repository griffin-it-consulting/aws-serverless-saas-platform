# First slice: Lambda, DynamoDB and Terraform

A small working cut of the design: create, list and read resources that belong to one tenant. **It has never been deployed.** It is tested offline. [Versión en español](README.es.md)

```mermaid
flowchart LR
    U["User"] -. JWT .-> A["HTTP API"]
    A -.-> L["Lambda"]
    L -. "1. USER# partition only" .-> D[("DynamoDB")]
    L -. "2. session tagged with the tenant" .-> R["Data role"]
    R -. "TENANT# partition of that tenant" .-> D
```

## Why two layers

1. The function reads the caller's membership. The token only says who the user is. It never says which tenant they may use.
2. The function cannot read tenant data with its own role. It asks for credentials tagged with one tenant, and IAM compares that tag with the DynamoDB partition key. A bug in the first check still cannot open another partition.

The cost of the second layer is one extra STS call per request. Caching those credentials per tenant is a later optimization that needs its own isolation test.

## Test it

```sh
python -m unittest discover -s first-slice/tests -v
terraform -chdir=first-slice/terraform init -backend=false
terraform -chdir=first-slice/terraform test
```

The Python tests use an in-memory DynamoDB that applies the same partition rule as the IAM policy. The Terraform tests check that the policy contains that rule. Neither proves how AWS evaluates it.

Static analysis with Checkov 3.2.495: 42 checks passed and 11 open. The open ones are customer-managed encryption keys, one year of logs, code signing, a dead-letter queue, a VPC, X-Ray and reserved concurrency. They are not needed to test isolation and must be decided before production.

## Pending in AWS

- [ ] Sign in with two Cognito users from different tenants and repeat the isolation cases.
- [ ] Use the tagged credentials directly against another partition and confirm `AccessDeniedException`.
- [ ] Measure latency and cost, including the STS call.
- [ ] Add a way to create tenants and memberships. Today an administrator must write those items.

This slice uses local Terraform state. Configure a protected remote backend before any shared use.
