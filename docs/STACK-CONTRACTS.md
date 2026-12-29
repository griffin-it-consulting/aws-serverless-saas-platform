# Terraform stack contracts

These contracts specify future Terraform inputs and outputs. Resource implementations are pending. The [first slice](../first-slice/README.md) is a separate, smaller root that tests tenant isolation before these stacks are built.

| Stack | Inputs | Outputs | Persistent ownership |
| --- | --- | --- | --- |
| 00 Bootstrap | Name, region, account, state retention, operator policy | Bucket ARN/name, state prefix, locking settings | State bucket, versioning, encryption and bootstrap access |
| 01 Foundation | Account, region, tags, optional OIDC subjects and buyer policies, KMS/budget opt-ins | KMS references, role ARNs, common tags | Federation, shared security and budget |
| 02 Identity/Data | Name, environment, Cognito settings, callbacks, PITR, retention | User pool ID/ARN, client ID, issuer, table ARN/name, stream ARN | Identity and tenant data |
| 03 Application | Identity/data outputs, artifact hashes, sizing, event profile | API URL/ID, Lambda aliases, event/queue identifiers | Application resources and dedicated roles |
| 04 Edge | API origin, optional domain/certificate, WAF selection | Distribution ID/domain, frontend bucket, runtime URL | Frontend delivery |

Each root has an independent state key containing product, environment and stack. Supply backend configuration separately from generated tfvars. Backend configuration contains references only. Enable S3 versioning, encryption, TLS-only access, Block Public Access and native locking.

Foundation can consume existing shared resources under explicit ownership inputs. Never duplicate centrally managed federation or security resources automatically. Runtime policies belong with the function or publisher that consumes the resource. API and worker roles have different actions and resources.

For deployment without a custom domain, Identity/Data starts with the OAuth application client pending final callback configuration. Once Edge returns its real hostname, a second reviewed Identity/Data update sets exact callback/logout URLs. Application Lambda and API depend on pool/client identifiers, not the callback list. This produces an ordered orchestration cycle without reciprocal Terraform graph dependencies.

Bootstrap initially requires an authorized buyer identity and local state, then a reviewed migration into its newly created backend. Bootstrap access and deployment role creation require a distinct account-owner responsibility. Existing state backends can be supplied directly.

Plan approvals bind account, region, environment, source revision, configuration hash, artifact hashes and saved-plan hash. Changes invalidate approval. State or plan files are excluded from packages. Detect drift before recovery. Protect persistent resources with service-side deletion controls and lifecycle protections, recognizing that removal of the Terraform resource configuration also removes its lifecycle guard.
