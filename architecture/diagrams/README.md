# Architecture diagrams

These diagrams describe the target design. The [first API slice](../../first-slice/README.md) has offline tests. The [overview](../../README.md#architecture) separates the implementation from the proposed asynchronous workflow.

Symbols from [AWS Architecture Icons](https://aws.amazon.com/architecture/icons/), July 2026. These independent designs are maintained by Griffin IT Consulting.

## High-Level AWS Architecture

![High-Level AWS Architecture](high-level.svg)

Cognito issues access tokens through a separate identity flow. Professional and Enterprise add EventBridge, SQS and workers. WAF at the edge is optional. Direct API origins require their own controls.

[Editable Mermaid](high-level.mmd) · [SVG](high-level.svg)

## Serverless Application Architecture

![Serverless Application Architecture](serverless-application.svg)

Application code and AWS adapters have distinct responsibilities. Proposed outbox delivery is enabled with the asynchronous profiles.

[Editable Mermaid](serverless-application.mmd) · [SVG](serverless-application.svg)

## Multi-Tenant Isolation Architecture

![Multi-Tenant Isolation Architecture](multi-tenant-isolation.svg)

Tenant B is outside Tenant A access. Enforce the same boundary on CRUD, pagination, administrative actions and background jobs. Pool shares infrastructure.

[Editable Mermaid](multi-tenant-isolation.mmd) · [SVG](multi-tenant-isolation.svg)

## Cognito Authentication Flow

![Cognito Authentication Flow](cognito-authentication.svg)

The public app client has no client secret. Backend verifies token_use and tenant authorization. Token storage and refresh require implementation and security testing.

[Editable Mermaid](cognito-authentication.mmd) · [SVG](cognito-authentication.svg)

## Tenant Authorization Flow

![Tenant Authorization Flow](authorization.svg)

Deny by default. Prevent last-admin removal and race conditions with transactional checks. Platform administrators manage lifecycle through separate operations.

[Editable Mermaid](authorization.mmd) · [SVG](authorization.svg)

## DynamoDB Data Architecture

![DynamoDB Data Architecture](dynamodb-data.svg)

PK prefixes include tenant identity for tenant-owned items. User-directory keys support discovery only. Authorization reads the canonical membership. Define bounded pages and optimistic versions.

[Editable Mermaid](dynamodb-data.mmd) · [SVG](dynamodb-data.svg)

## Event-Driven Architecture

![Event-Driven Architecture](event-driven.svg)

Separate EventBridge target DLQ captures delivery failures. Worker validates event schema and tenant/job ownership, then commits idempotent results. Outbox reconciliation must recover beyond stream retention.

[Editable Mermaid](event-driven.mmd) · [SVG](event-driven.svg)

## Frontend Delivery Architecture

![Frontend Delivery Architecture](frontend-delivery.svg)

Use private S3 and Block Public Access. Preserve API errors. Forward Authorization. Disable API caching. ACM viewer certificate is in us-east-1.

[Editable Mermaid](frontend-delivery.mmd) · [SVG](frontend-delivery.svg)

## IAM and Security Architecture

![IAM and Security Architecture](iam-security.svg)

Build jobs require no AWS role. Cloud delivery requires explicit buyer activation and approval tied to a saved plan. Shared execution roles still require tenant authorization in application code.

[Editable Mermaid](iam-security.mmd) · [SVG](iam-security.svg)

## Terraform Stack Architecture

![Terraform Stack Architecture](terraform-stacks.svg)

Five separately owned states. Finalization updates Identity/Data with an explicit callback contract when using a generated CloudFront hostname. Existing domain configuration avoids that late URL discovery.

[Editable Mermaid](terraform-stacks.mmd) · [SVG](terraform-stacks.svg)

## Deployment Orchestration

![Deployment Orchestration](deployment.svg)

Future deployment design. Development Mode blocks cloud execution. Plan or configuration changes invalidate approval. Resume uses verified checkpoints and current state.

[Editable Mermaid](deployment.mmd) · [SVG](deployment.svg)

## Observability Architecture

![Observability Architecture](observability.svg)

Correlation IDs connect operations. Exclude tokens and personal payloads from logs. Bound metric cardinality. Budgets deliver cost notifications with delay. Per-tenant usage controls belong in the application.

[Editable Mermaid](observability.mmd) · [SVG](observability.svg)

## Local Development Architecture

![Local Development Architecture](local-development.svg)

Planned sandbox. Local identity code must be excluded from Lambda artifacts. Test cloud adapters separately with provider mocks and fake SDK clients. Local behavior requires executable acceptance tests.

[Editable Mermaid](local-development.mmd) · [SVG](local-development.svg)

## Product Installation Flow

![Product Installation Flow](installation.svg)

Full installation flow is the target product contract. This architecture edition provides diagrams, contracts and local documentation validation. Complete product engineering remains tracked separately.

[Editable Mermaid](installation.mmd) · [SVG](installation.svg)

Diagram styling uses a light canvas, white service cards and dark text.
