# Validation evidence

## First slice — 2026-12-29

Run locally on Windows with Python 3.10 and Terraform 1.17.1. Nothing was deployed.

| Check | Result | What it does not prove |
| --- | --- | --- |
| Tenant isolation tests | 8 passed | They use an in-memory DynamoDB, not the real service |
| Terraform mock tests | 3 passed | They check the policy text, not how IAM evaluates it |

## Local run with screenshots — 2026-12-26

Commit `5dc27fd` was cloned from GitHub and run on Windows with Python 3.10.11 and fictitious data. This is not evidence of AWS. The application and its infrastructure have not been built, so there is nothing to deploy yet. [Screenshots](README.md#tested-locally)

| What was tested | Result |
| --- | --- |
| A task arrives for the first time | Accepted (`eligible`) |
| The same task arrives again | Detected as repeated (`duplicate`) |
| The task belongs to another company | Rejected (`owner_mismatch`) |
| The company is inactive | Rejected (`inactive_tenant`) |
| Design files | 82 checked, 14 diagrams, no errors |
| Automated tests | 11 passed |

## Hosted checks — 2026-12-25

- [Checks](https://github.com/griffin-it-consulting/aws-serverless-saas-platform/actions/runs/51781880065) on Linux and Windows, Python 3.12: 11 contract and replay tests, the architecture validator (zero errors), the replay example and packaging passed.
- [Security](https://github.com/griffin-it-consulting/aws-serverless-saas-platform/actions/runs/51781880163): Gitleaks, actionlint, Ruff and pip-audit reported no findings. Gitleaks used to mistake two file hashes in `manifest.json` for keys; [its configuration](security/gitleaks.toml) now accepts only values that are exactly a SHA-256 in that file.

## Hosted checks — 2026-12-24

[GitHub Actions run](https://github.com/griffin-it-consulting/aws-serverless-saas-platform/actions/runs/51613915937) on Linux and Windows, Python 3.12: 11 contract and replay tests, the architecture validator (zero errors), the replay example and packaging passed.

## Local checks — 2026-12-05

Windows · Python 3.10.11

| Check | Result | Scope |
| --- | --- | --- |
| Local architecture validator | Passed, zero errors | Local links, JSON syntax, SVG XML and fourteen graph assets |
| Contract unit tests | 8 passed | Profile schema, mandatory security flags, development guard, bounds and event schema |
| Visual inspection | Passed for representative assets | Rendered banner and high-level diagram in Chromium |
| Deterministic archive | Passed | Two consecutive archive builds produced identical SHA-256 |
| Extracted manifest | Passed | All 73 listed source files matched their hashes |
| Clean extraction validator | Passed | All 74 archive files inspected with zero errors |
| Clean virtual environment | Passed | Public pinned test dependencies installed on Windows |
| Extracted contract tests | 8 passed | Tests executed from the extracted package using its fresh virtual environment |

Run `python scripts/validate.py` for architecture integrity. Install requirements-test.txt in a local virtual environment and run `python -m unittest discover -s tests -v` for contract tests. Run `python scripts/package.py` for deterministic packaging. The final archive digest is stored in dist/checksums.sha256.

These checks validate architecture artifacts and schemas. They do not exercise runtime tenant authorization. Terraform format/init/validate/mock tests, application tests, frontend build, infrastructure scans and live AWS integration remain unexecuted.

Package reproducibility covers the source archive under equivalent inputs. Full application build reproducibility, dependency hash locking and service behavior remain separate acceptance work.

## Not implemented

- The five Terraform stacks, their modules and their tests.
- The React frontend and its Cognito sign-in.
- The full Python API and background workers. The [first slice](first-slice/README.md) covers only three routes for one entity.
- The local sandbox, and the isolation tests against real AWS services.
- The product CLI, installers and deployment automation.
- Application and infrastructure scans, a dependency inventory (SBOM) and verified regional prices.
- Any deployment or test in AWS.
