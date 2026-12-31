<img src="assets/banner.png" alt="Griffin IT Consulting™ · AWS SERIES 04 / 07 · Serverless SaaS · Tenant isolation · Local tests · Emanuel G. Michea" width="100%">

# Multi-tenant serverless design, with a first slice in code

[Español](README.es.md) · [![Checks](https://github.com/griffin-it-consulting/aws-serverless-saas-platform/actions/workflows/checks.yml/badge.svg?branch=main)](https://github.com/griffin-it-consulting/aws-serverless-saas-platform/actions/workflows/checks.yml)

**Status: design. It has never been deployed to AWS.**

- **Problem:** in software shared by several companies, a mistake must not show one company's data to another.
- **What I built:** the complete design and a first part in code that creates, lists and reads data separated by customer.
- **Technologies:** Lambda, DynamoDB, API Gateway, Cognito, IAM, Terraform and Python.
- **Result:** 8 isolation tests and 3 Terraform tests pass, all without connecting to AWS.
- **Limit:** the tests use a simulated DynamoDB. It still has to be confirmed that AWS applies the access rule the same way.

<a id="architecture"></a>

## What exists and what is design

![The API uses a verified subject, a membership lookup and a tagged session to restrict DynamoDB access to one tenant. Tests use simulated services.](assets/architecture-en.svg)

Both DynamoDB symbols refer to one table. The function checks membership first, then requests a session tagged for the selected tenant. IAM enforcement still needs a live test.

[Open full size](assets/architecture-en.svg) · [Detailed views](architecture/diagrams/README.md) · [Implementation](first-slice/app/handler.py) · [AWS Architecture Icons](https://aws.amazon.com/architecture/icons/)

The [five stack contracts](docs/STACK-CONTRACTS.md) describe the full design. [Run the isolation tests](first-slice/README.md).

## Try it

With Python 3.10 or later, and no AWS account:

```bash
git clone https://github.com/griffin-it-consulting/aws-serverless-saas-platform.git
cd aws-serverless-saas-platform
python -m unittest discover -s first-slice/tests -v
```

One of the tests tries to read another customer's data and checks that it is rejected. [First slice, step by step](first-slice/README.md)

<a id="tested-locally"></a>

## Tested locally

[![A repeated job is detected and another customer's job is rejected](assets/evidence-1920/01-tareas-repetidas-y-validacion.png)](assets/evidence-full-hd/01-tareas-repetidas-y-validacion.png)

[Full HD · 1920 × 1080](assets/evidence-full-hd/01-tareas-repetidas-y-validacion.png) · [No margins](assets/evidence-1920/01-tareas-repetidas-y-validacion.png) · [Original](assets/local-test/01-tareas-repetidas-y-validacion.png)

<details>
<summary>View all 2 screenshots and resolutions</summary>

The enlargements preserve the original content. The Full HD version adds margins to avoid cropping.

| Screenshot | Full HD | No margins | Original |
| --- | --- | --- | --- |
| 01 · Retries and tenant isolation | [Full HD](assets/evidence-full-hd/01-tareas-repetidas-y-validacion.png) | [1920 × 915](assets/evidence-1920/01-tareas-repetidas-y-validacion.png) | [Original](assets/local-test/01-tareas-repetidas-y-validacion.png) |
| 02 · Contract and retry tests | [Full HD](assets/evidence-full-hd/02-pruebas.png) | [1920 × 915](assets/evidence-1920/02-pruebas.png) | [Original](assets/local-test/02-pruebas.png) |

</details>

The screenshot is from December 26, 2026 and shows the design simulator, which came before the first slice: it detects a repeated job and rejects one from another customer. [Record](VALIDATION.md)

## Isolation decisions

**The token says who you are, not which customer you belong to.** The function looks up that relationship in the database. Data sent by the browser cannot change the customer.

**IAM checks the customer too.** The function asks for a temporary credential marked with one customer and limited to that customer's data. If the first check has a bug, the second still stands.

**A single table for everyone.** It is simpler to operate than one table per customer. In exchange, isolation depends on each record's key, which is why it has its own tests.

## Before calling it a product

1. Deploy the first slice and repeat the tests with two real Cognito users.
2. Measure the latency and cost of asking for a credential on every request.
3. Add customer sign-up. Today those records are written by hand.
4. Resolve the [11 Checkov findings](first-slice/README.md) that remain open.

[Design detail](docs/DETAILS.md) · [Data model](docs/DATA-MODEL.md) · [Threats](architecture/threat-model/README.md) · [Decisions](ARCHITECTURE-DECISIONS.md)

[Evaluation license](LICENSE)

---

<a name="credentials"></a>
<p>
  <strong>Emanuel G. Michea</strong> &nbsp;·&nbsp; <sub>Cloud Engineer</sub><br>
  <sub>
    <a href="https://www.credly.com/badges/c7b45e88-75bf-41cf-9637-da95e00c4543"><img src="assets/credentials/aws-developer-associate.png" height="30" width="30" align="middle" alt="">&nbsp;AWS Certified Developer – Associate</a><br>
    <a href="https://www.credly.com/badges/896d0fff-96f8-4eb8-8428-bc3d9430b7ce"><img src="assets/credentials/comptia-security-plus.png" height="30" width="30" align="middle" alt="">&nbsp;CompTIA Security+ ce</a><br>
    <a href="https://www.credly.com/badges/f972389d-ac86-4ac6-8838-763461348dc6"><img src="assets/credentials/amd-rocm-associate.png" height="30" width="30" align="middle" alt="">&nbsp;AMD ROCm Certified Associate</a>
  </sub>
</p>
<p>
  <sub><a href="https://www.linkedin.com/in/emanuel-g-michea-b6b202449/"><img src="assets/credentials/linkedin.svg" height="22" width="22" align="middle" alt="">&nbsp;LinkedIn</a>&nbsp;&nbsp;&nbsp;<a href="mailto:emanuelgm1998@gmail.com"><img src="assets/credentials/email.svg" height="19" width="19" align="middle" alt="">&nbsp;Email</a></sub>
</p>
