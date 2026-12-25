# Architecture specification

## Status and scope

This repository edition publishes the architecture specification and machine-readable contracts. Terraform resources, application, production CLI and deployment automation remain implementation work. Diagrams depict the proposed design. See [what is not implemented](../VALIDATION.md#not-implemented).

## Trust boundaries

The browser is untrusted. Cognito authenticates users independently of the application traffic path. The gateway validates JWT signatures, issuer, audience/client ID, expiry and route scopes. The backend verifies access-token use and authorizes every requested tenant against canonical membership data. Never derive permission from user-editable Cognito attributes.

The application boundary contains regional Lambda, DynamoDB, EventBridge and SQS resources. CloudFront is global. IAM roles isolate service responsibilities. Pool isolation is enforced in application access paths, with negative tests required before acceptance. Application roles can access multiple tenants at the AWS level, which creates a residual risk if authorization code is bypassed.

The control plane has separate operator permissions, bootstrap ownership and protected delivery roles. Platform administrators can create or suspend tenants through explicit control-plane operations. Business data access still requires membership. Tenant administrators manage members and resources inside their own tenant.

## Request flow

The frontend uses Authorization Code with PKCE S256 and exact callback URIs. A public app client has no secret. JWT access tokens are sent through Authorization. The gateway requires application scopes. Backend authorization resolves the subject, canonical membership, active tenant and operation permission before repository calls.

CloudFront uses explicit API behaviors for /api and /api/*. Those behaviors disable caching and forward Authorization, query strings and required headers. The static behavior uses S3 REST endpoints, OAC and Block Public Access. SPA rewrites apply only to known navigation routes. Missing assets and API errors preserve their original HTTP status.

## Data flow

Canonical membership reads and sensitive authorization mutations use DynamoDB transactions where required to prevent revocation races. Resource updates use optimistic versions. Listing uses Query with bounded Limit and tenant-validated continuation keys. A separate user membership directory supports tenant discovery and is never sufficient to authorize access.

Job acceptance persists a job and outbox event atomically. A stream consumer publishes outbox events to EventBridge and retries partial PutEvents failures. A reconciliation query over pending outbox records is required to recover records beyond stream retention. The worker loads the canonical job and verifies tenant and ownership before applying an idempotent transition. Idempotency retention must exceed the supported replay period.

## Regional and global resources

API Gateway HTTP API, Cognito, Lambda, DynamoDB, SQS, EventBridge, logs and KMS belong to the chosen region. CloudFront and Route 53 have global scope. ACM for the CloudFront viewer certificate and WAF resources with CLOUDFRONT scope use us-east-1. API origin certificates are regional. IAM is account-wide.

## Optional features

Professional and Enterprise introduce the asynchronous path. Customer-managed KMS keys, WAF, custom domains, Route 53 and PITR require explicit selections. Step Functions remains a proposed extension until a concrete workflow and implementation exist. Lambda has no VPC attachment in the reference topology.

## Recovery and limits

Code rollback selects a previous immutable Lambda version or frontend artifact. Infrastructure recovery requires a fresh reviewed plan against current state. DynamoDB recovery restores data into a new table and requires verified cutover. Tenant suspension blocks new activity and governs pending job execution. Retention, deletion, exports and last-administrator protection require explicit acceptance tests.

Pool tenants share service quotas and partition capacity. Prefixing a partition key does not remove hot-key limits. Introduce sharding only after measuring access patterns. Bound request sizes, job creation rates, concurrency, log retention and query page sizes. Budget alerts provide delayed notification and require independent operational controls.

## Source references

- [API Gateway HTTP and REST capabilities](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-vs-rest.html)
- [JWT authorizers](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-jwt-authorizer.html)
- [S3 origin access control](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/private-content-restricting-access-to-s3.html)
- [SaaS tenant isolation](https://docs.aws.amazon.com/whitepapers/latest/saas-architecture-fundamentals/tenant-isolation.html)
- [Transactional outbox](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html)
- [Lambda SQS configuration](https://docs.aws.amazon.com/lambda/latest/dg/services-sqs-configure.html)
- [Terraform S3 backend](https://developer.hashicorp.com/terraform/language/backend/s3)
