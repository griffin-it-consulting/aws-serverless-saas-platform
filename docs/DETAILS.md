# Multi-tenant serverless design

[Español](DETALLES.es.md)

> This page keeps the detail of the version tested on December 26, 2026. Later changes are in the [validation record](../VALIDATION.md). Start with the [README](../README.md) for a summary.

## Tested locally

The **in-memory simulator** detected a duplicate job and rejected a job from another tenant.

26 Dec 2026 · Windows · Python 3.10.11 · Base revision [`5dc27fd`](https://github.com/griffin-it-consulting/aws-serverless-saas-platform/commit/5dc27fd3a8248068d93cfc2044144a65c4bcb59e)

<p><a href="../assets/local-test/01-tareas-repetidas-y-validacion.png">
  <picture>
    <source media="(max-width: 700px)" srcset="../assets/evidence-mobile-en.svg">
    <img src="../assets/evidence-en.svg" width="100%" alt="Test summary · LOCAL SIMULATION · 4 cases simulated. First request eligible. Retry duplicate. Wrong tenant owner_mismatch. Inactive tenant inactive_tenant.">
  </picture>
</a></p>

[Original screenshot · 1280 × 610](https://raw.githubusercontent.com/griffin-it-consulting/aws-serverless-saas-platform/main/assets/local-test/01-tareas-repetidas-y-validacion.png) · [Cinema mode](https://griffin-it-consulting.github.io/?lang=en#evidence-serverless-saas-platform) · [Validation record](../VALIDATION.md#local-run-with-screenshots--2026-12-26)

<details>
<summary><b>View both original screenshots</b></summary>

**01 · Simulator decisions and design validation**

[![PowerShell shows four replay decisions and a validation run covering 82 files and 14 diagrams with zero errors.](../assets/local-test/01-tareas-repetidas-y-validacion.png)](https://raw.githubusercontent.com/griffin-it-consulting/aws-serverless-saas-platform/main/assets/local-test/01-tareas-repetidas-y-validacion.png)

[PNG · 1280 × 610](../assets/local-test/01-tareas-repetidas-y-validacion.png) · [Cinema mode](https://griffin-it-consulting.github.io/?lang=en#evidence-serverless-saas-platform)

**02 · Local tests at the original revision**

[![Local tests at the original revision](../assets/local-test/02-pruebas.png)](https://raw.githubusercontent.com/griffin-it-consulting/aws-serverless-saas-platform/main/assets/local-test/02-pruebas.png)

[PNG · 1280 × 610](../assets/local-test/02-pruebas.png) · [Cinema mode](https://griffin-it-consulting.github.io/?lang=en#evidence-serverless-saas-platform/2)

</details>

- **Coverage** · Four in-memory cases. The reference run passed 12 tests per operating system. [CI](https://github.com/griffin-it-consulting/aws-serverless-saas-platform/actions/runs/51962236080)
- **Security** · Secrets, Python code and known dependency vulnerabilities. [Scan](https://github.com/griffin-it-consulting/aws-serverless-saas-platform/actions/runs/52077188177)

> **Test boundary.** Tenant isolation in AWS remains to be implemented and tested. [Scope](#scope)

<details>
<summary><b>Results and test conditions</b></summary>

**The simulator caught the retry and rejected a job from another tenant.** The first request returned `eligible` and the retry returned `duplicate`. The other cases returned `owner_mismatch` and `inactive_tenant`. This Windows run checked design rules. Tenant isolation in AWS remains unimplemented and untested.

| What was tested | Result |
| --- | --- |
| A task arrives for the first time | Accepted (`eligible`) |
| The same task arrives again | Detected as repeated (`duplicate`) |
| The task belongs to another company | Rejected (`owner_mismatch`) |
| The company is inactive | Rejected (`inactive_tenant`) |
| Design files | 82 checked, 14 diagrams, no errors |
| Automated tests in the original screenshot | 11 passed |

Local test with synthetic data. See [Try it](#try-it) for the commands.

</details>

### GitHub Actions verification

[Automated checks](https://github.com/griffin-it-consulting/aws-serverless-saas-platform/actions/runs/52077188265) · [Security](https://github.com/griffin-it-consulting/aws-serverless-saas-platform/actions/runs/52077188177) · [0839849](https://github.com/griffin-it-consulting/aws-serverless-saas-platform/commit/08398491f3e86a7675ecd3baa778ecfbda7a5351)

<details>
<summary><b>Reference run and methodology</b></summary>

**GitHub Actions** · [Event contract and four simulator outcomes on Ubuntu and Windows](https://github.com/griffin-it-consulting/aws-serverless-saas-platform/actions/runs/51962236080) · [1c18078](https://github.com/griffin-it-consulting/aws-serverless-saas-platform/commit/1c18078c4eb4ab66089a02fe5c60df022f4d7485)

**12 tests passed on each operating system.** The simulator evaluated four cases in memory. No AWS application was deployed.

</details>

## Architecture

![Local test · event contract. JSON event → Python → In-memory state. Proposed AWS design · not deployed. API Gateway → AWS Lambda → DynamoDB.](../assets/architecture-en.svg)

**What happens after a restart?** The example detects duplicates in a single process. A restart clears its history. Isolation in AWS requires an implementation with persistent state.

**Next validation.** Replay the event across a restart and check for one durable transition. Independently verify that a different tenant cannot read the record.

[Architecture view](../assets/architecture-en.svg) · [Simulator](../scripts/replay.py) · [Console test](../tests/test_replay_console.py) · [Related screenshot](../assets/local-test/02-pruebas.png)

The design proposes a web page delivered by CloudFront, sign-in with Cognito and an API built on Lambda functions. Every operation must check the company, the role and the owner of the data before reaching DynamoDB.

[14 editable diagrams](../architecture/diagrams/README.md) · [Design decisions](../ARCHITECTURE-DECISIONS.md) · [Specification](../architecture/ARCHITECTURE.md) · [Overview](../architecture/diagrams/high-level.png)

<details>
<summary><b>Technical details</b></summary>

- **Access.** Cognito with PKCE, verified tokens and memberships stored on the server.
- **Data.** DynamoDB keys per company, bounded queries and version control.
- **Jobs.** Transactional outbox, EventBridge, SQS and separate dead-letter queues.
- **Planned application.** React, TypeScript and Python on Lambda.
- **Profiles.** `starter` covers the basic application. `professional` adds events and queues. `enterprise` adds per-environment control. They are design configurations: they do not create resources yet.

[Configuration](CONFIGURATION.md) · [Operations](OPERATIONS.md) · [AWS Well-Architected](WELL-ARCHITECTED.md)

| Folder | Contents |
| --- | --- |
| [architecture](../architecture/) | Specification, diagrams and threat model |
| [contracts](../contracts/) / [config](../config/) | Event and configuration formats |
| [docs]() | Data, parts, operations and future deployment |
| [scripts](../scripts/) / [tests](../tests/) | Validation, example and tests |

</details>

<details>
<summary><b>Problem, decisions and deliverables</b></summary>

## The problem

You are going to build software that several companies will use at once. Before paying for development, someone has to answer:

- How do you stop one company from seeing another company's data?
- Who can create, read, change or delete each thing?
- What happens if a background job runs twice?
- Which parts have to be built, and in what order?

Finding these gaps halfway through development means redoing work.

## What this demonstration delivers

It is the design of software for several companies (SaaS) on AWS serverless services, ready to review and discuss before it is programmed.

**It is a design, not an application.** It does not include the complete software. A [first slice](../first-slice/README.md) with Lambda, DynamoDB and Terraform was added later, and has not been deployed. What does run today is the design validation and an example of repeated jobs.

| Question | What you can look at |
| --- | --- |
| How are companies kept apart? | [Access rules](../architecture/diagrams/authorization.svg) and a [data model](DATA-MODEL.md) per company |
| What could go wrong? | A [threat model](../architecture/threat-model/README.md) |
| What if a job is repeated? | An example that detects the repeat and rejects another company's job |
| What has to be built? | [Five parts](STACK-CONTRACTS.md) with their boundaries and dependencies |
| What will it cost? | A [guide to calculating it](../COST-ESTIMATION.md) for three usage scenarios, without prices yet |

</details>

## Try it

Replay four cases in memory and validate the design contracts locally. The simulation uses no AWS resources.

<details>
<summary><b>Run the local test step by step</b></summary>

Everything here runs on your computer. You need Git and Python 3.10 or later. No AWS account is needed and nothing is created in AWS.

**Windows (PowerShell)**

```powershell
git clone https://github.com/griffin-it-consulting/aws-serverless-saas-platform.git
cd aws-serverless-saas-platform
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe scripts/replay.py
.\.venv\Scripts\python.exe scripts/validate.py
```

**Linux (Bash)**

```bash
git clone https://github.com/griffin-it-consulting/aws-serverless-saas-platform.git
cd aws-serverless-saas-platform
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements-test.txt
.venv/bin/python scripts/replay.py
.venv/bin/python scripts/validate.py
```

The first example sends the same fictitious job in four situations:

| Situation | Response |
| --- | --- |
| It arrives for the first time | `eligible` (can be processed) |
| It arrives again | `duplicate` |
| It belongs to another company | `owner_mismatch` (rejected) |
| The company is inactive | `inactive_tenant` (rejected) |

The example works in memory. A real system must store this control durably. `validate.py` checks the design's files and diagrams.

[Tests and package](../QUICKSTART.md)

</details>

## Scope

[Full validation record](../VALIDATION.md) · Coverage, risks and open checks

<details>
<summary><b>Coverage, previous checks and limitations</b></summary>

**This is a demonstration with fictitious data.** The companies, jobs and configurations are examples. They do not come from a client, and this repository reports no client results.

**What was checked.** On 25 December 2026, GitHub Actions passed [11 contract and repetition tests, the design validation and packaging](https://github.com/griffin-it-consulting/aws-serverless-saas-platform/actions/runs/51781880065), on Linux and Windows. The [security scan](https://github.com/griffin-it-consulting/aws-serverless-saas-platform/actions/runs/51781880163) found no secrets and no vulnerabilities in the dependencies. The same checks run on every change.

**What still has to be built**

- The web page, the API, the background jobs and the database.
- The Terraform code and the installers.
- The tests that prove one company cannot read another company's data.

**What has not been deployed or tested in AWS.** Nothing in this design has been created in an AWS account. Separation between companies, load and recovery are described but not proven.

**Other limits**

- Companies would share infrastructure and service quotas. One with heavy use can affect the others, and that needs load testing.
- The web application firewall (WAF) and point-in-time database recovery are off in the profiles.
- The automated scan covers only the design files. It cannot prove the security of an application that does not exist yet.

**Costs and safety.** Running the examples creates no AWS charges. Building and operating the system would, and there is no estimate in dollars yet. A budget alert warns but does not stop spending. [Security](../SECURITY.md)

</details>
