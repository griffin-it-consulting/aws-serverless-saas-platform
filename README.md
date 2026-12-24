<div align="center">

<a href="https://github.com/griffin-it-consulting"><img src="assets/banner.png" alt="AWS Serverless SaaS Platform" width="100%"></a>

# AWS Serverless SaaS Platform

**Define tenant boundaries and test job retries before building the SaaS application.**

[![Check status](https://github.com/griffin-it-consulting/aws-serverless-saas-platform/actions/workflows/checks.yml/badge.svg?branch=main)](https://github.com/griffin-it-consulting/aws-serverless-saas-platform/actions/workflows/checks.yml)

AWS Architecture Series 04/07 &nbsp;·&nbsp; Architecture edition V3 &nbsp;·&nbsp; Platform target 1.0.0 &nbsp;·&nbsp; [Español](README.es.md)

[Architecture](#architecture) &nbsp;·&nbsp; [Quick start](#quick-start) &nbsp;·&nbsp; [Validation](#security-and-assurance) &nbsp;·&nbsp; [Commercial enquiries](#delivery-and-commercial-enquiries)

</div>

A serverless SaaS architecture for authenticated APIs, tenant workspaces and background jobs in the buyer's AWS account. The design brings together private frontend delivery, Cognito identity and tenant-scoped data access. Five stack contracts separate shared infrastructure, persistent identity and data, application services and edge delivery.

This release contains the architecture specification, editable diagrams, configuration contracts and local validation tools. Terraform resources, the reference application and the product CLI remain pending implementation. [Delivery status](IMPLEMENTATION-STATUS.md)

## Architecture

![High-level AWS architecture with private frontend delivery, authenticated API and tenant-scoped data](architecture/diagrams/high-level.png)

CloudFront serves the frontend from private S3 through Origin Access Control and routes API requests to API Gateway. Cognito issues access tokens through a separate identity flow. Lambda verifies tenant membership, role and resource ownership before accessing DynamoDB. The event-enabled profiles add EventBridge, SQS, workers and dead-letter queues.

[14 architecture diagrams](architecture/diagrams/README.md) · [Architecture decisions](ARCHITECTURE-DECISIONS.md) · [Threat model](architecture/threat-model/README.md)

## Quick start

From the repository root, use Python 3.10 or later to validate the architecture files and generate the source package.

**PowerShell**

```powershell
python .\scripts\validate.py
python .\scripts\package.py
```

**Bash**

```bash
python3 scripts/validate.py
python3 scripts/package.py
```

The package command writes the architecture ZIP, per-file manifest and SHA-256 checksum. Both commands run on Linux and Windows in every check. [Full quick start and contract tests](QUICKSTART.md) · [Compatibility](COMPATIBILITY.md) · [Future buyer deployment](docs/DEPLOYMENT.md)

## Business value

For SaaS founders, engineering leads and architecture consultants defining an AWS product before implementation. The deliverable makes tenant boundaries, data ownership and background processing explicit enough to review and scope the build.

| Team need | Delivered mechanism | Practical value |
| --- | --- | --- |
| Define tenant access before coding | Membership, authorization and tenant-scoped data contracts | Establish the access rules that implementation and tests must enforce. |
| Separate application and infrastructure ownership | Five stack contracts and architecture decisions | Identify dependencies, state boundaries and handover responsibilities. |
| Plan asynchronous behavior and recovery | Outbox, queue, idempotency and failure-flow specifications | Scope worker implementation and operational acceptance. |

**Evaluation outcome:** one tenant scenario traced from identity through data and background jobs, an open-decision list and criteria for scoping implementation. This edition delivers the design; it contains no deployable SaaS application or Terraform resources.

[Commercial brief and evaluation](COMMERCIAL-BRIEF.md) · [Choose another solution](https://github.com/griffin-it-consulting/griffin-it-consulting/blob/main/SOLUTIONS.md)

### What happens when the same job arrives twice?

The sample returns `eligible` on first delivery and `duplicate` on replay. A mismatched tenant returns `owner_mismatch`. This exercise compares a synthetic event with a job snapshot in memory. A production worker still needs durable, atomic processing.

**Run locally** · Python 3.10+ with [requirements-test.txt](requirements-test.txt) · [Implementation](scripts/replay.py) · [Tests](tests/test_replay.py)

```sh
python scripts/replay.py
```

## Capabilities

The architecture specifies the following controls and application responsibilities.

- **Private delivery.** S3 Block Public Access, CloudFront OAC, HTTPS, security headers and optional custom domains. SPA routing preserves API errors, and authenticated API caching is disabled.
- **Identity and tenant isolation.** Cognito Authorization Code with PKCE, verified access tokens and backend-owned memberships. Pool tenants share infrastructure, with permission and resource ownership checks on every operation.
- **Data access.** DynamoDB partition keys scoped to tenants, bounded queries, validated pagination and optimistic versions. Sensitive writes require transactional authorization checks.
- **Event processing.** A transactional outbox, EventBridge routing, SQS buffering and idempotent worker transitions. Delivery and processing failures have separate recovery paths.
- **Operations and delivery.** Independent Lambda roles, versions, aliases and concurrency limits. CloudWatch telemetry, retention and budget notifications accompany five separately owned stack contracts and reviewed future deployment.

The target application uses React, TypeScript and Vite with Python Lambda handlers. Its workspace covers login, tenant selection, resource CRUD, membership administration and job status. The planned local sandbox uses separate test identity and data adapters. [Application and local design](architecture/ARCHITECTURE.md) · [Data model](docs/DATA-MODEL.md) · [Stack contracts](docs/STACK-CONTRACTS.md)

## Profiles and integration

| Profile | Defined scope | Intended use |
| --- | --- | --- |
| Starter | Authenticated API, tenant CRUD, private frontend and baseline monitoring | Initial SaaS application with a small footprint |
| Professional | Starter plus events, queues, workers and extended operations | SaaS teams with asynchronous workloads |
| Enterprise | Shared core, environment governance and explicitly selected controls | Multiple controlled environments |

All profile examples start in Development Mode with tenant isolation and authorization required. WAF and point-in-time recovery default to disabled. Custom domains and customer-managed KMS require explicit configuration during implementation. The product is designed to operate independently, with shared-resource ownership contracts for future portfolio integration. [Configuration and ownership](docs/CONFIGURATION.md) · [Profile contracts](docs/PROFILES.md) · [Costs](COST-ESTIMATION.md)

## Security and assurance

**On every change:** GitHub Actions runs 11 contract and replay tests, the architecture validator and packaging on Linux and Windows. [See the results](https://github.com/griffin-it-consulting/aws-serverless-saas-platform/actions/workflows/checks.yml)

The design requires verified identity, canonical memberships and tenant-specific resource access in every profile. Platform administration and tenant administration have distinct responsibilities. The API origin retains independent authentication and throttling, and optional CloudFront WAF has an explicitly documented coverage boundary. [Controls](SECURITY.md) · [Tenant authorization flow](architecture/diagrams/authorization.svg) · [AWS Well-Architected alignment](docs/WELL-ARCHITECTED.md)

Bounded queries, concurrency limits, outbox publication and idempotency address scaling and retry behavior. Hot tenants and shared service quotas require load testing. Lambda versions, frontend artifacts, infrastructure state and data recovery have separate procedures. The cost model defines three workload scenarios, with regional prices and numeric estimates pending verification. [Operational trade-offs](docs/OPERATIONS.md) · [Cost methodology](COST-ESTIMATION.md)

The recorded local run passed **eight contract tests**, repeated after extraction in a fresh virtual environment. Architecture validation reported **zero errors**, the packaged file manifest matched its hashes, and two equivalent ZIP builds produced the same SHA-256. These results cover the published architecture and schemas. Application isolation tests, Terraform validation, security scanners, complete product installation and live AWS integration remain pending. [Validation evidence](VALIDATION.md) · [Engineering report](FINAL-ENGINEERING-REPORT.md)

## Repository map

<details>
<summary><b>Show the folders</b></summary>

| Path | Purpose |
| --- | --- |
| [architecture](architecture/) | Architecture specification, fourteen editable diagrams and threat model |
| [config](config/) | Draft configuration schema and YAML example |
| [profiles](profiles/) | Starter, Professional and Enterprise input contracts |
| [contracts](contracts/) | Versioned background-job event schema |
| [docs](docs/) | Data model, stack ownership, operations and deployment design |
| [scripts](scripts/) | Local architecture validation and deterministic ZIP packaging |
| [tests](tests/) | Configuration invariants and event-schema acceptance checks |

</details>

## Delivery and commercial enquiries

[Download Architecture V3](https://github.com/griffin-it-consulting/aws-serverless-saas-platform/releases/tag/architecture-v3) · [Delivery status](IMPLEMENTATION-STATUS.md) · [Commercial scope](PRODUCT.md) · [License status](LICENSE)

To scope an engagement, [contact Emanuel Gonzalez Michea](https://www.linkedin.com/in/emanuel-gonzalez-michea/) with your intended use, existing environment and acceptance requirements. Licensing, implementation, pricing and support are agreed separately; no managed service or SLA is included by this repository.

<details>
<summary><b>What is included and what remains to be agreed</b></summary>

Architecture V3 is an architecture and implementation-planning package. It can support a scoped design review or future build engagement, subject to agreed licensing.

| Included in this edition | Separate implementation scope |
| --- | --- |
| Architecture specification, 14 editable diagrams and decisions | Terraform resources and deployment automation |
| Identity, tenancy, data and event contracts | Frontend, API, workers and product CLI |
| Profile examples, schemas and eight contract tests | Runtime authorization, isolation, load and recovery tests |
| Operating design, cost methodology and deterministic source ZIP | Live AWS integration, verified estimates and production acceptance |

**Evaluation path:** review the tenant and stack contracts → validate the architecture package → agree application requirements → define implementation milestones and acceptance tests.

The ZIP includes a per-file SHA-256 manifest and outer checksum. Release assets are versioned snapshots. Target version 1.0.0 describes the planned platform, not a completed application. Final use and redistribution rights require an owner-approved license.

</details>

## Author and credentials

**Emanuel González Michea** &nbsp;·&nbsp; [GitHub](https://github.com/griffin-it-consulting) &nbsp;·&nbsp; [LinkedIn](https://www.linkedin.com/in/emanuel-gonzalez-michea/)

<a href="https://www.credly.com/badges/c7b45e88-75bf-41cf-9637-da95e00c4543"><img src="assets/aws-developer.png" height="40" alt="AWS Certified Developer – Associate" title="AWS Certified Developer – Associate"></a> &nbsp; <a href="https://www.credly.com/badges/896d0fff-96f8-4eb8-8428-bc3d9430b7ce"><img src="assets/security-plus.png" height="40" alt="CompTIA Security+ ce" title="CompTIA Security+ ce"></a>

<div align="center">

← [03 Container Platform](https://github.com/griffin-it-consulting/aws-container-platform) &nbsp;·&nbsp; [Full series](https://github.com/griffin-it-consulting/griffin-it-consulting/blob/main/README.en.md#aws-architecture-series) &nbsp;·&nbsp; [05 Cloud Security & CSPM](https://github.com/griffin-it-consulting/aws-cloud-security-platform) →

</div>
