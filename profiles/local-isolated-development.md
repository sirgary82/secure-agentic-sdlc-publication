# Local isolated development — constructed L2 target

**Status:** Worked architecture-neutral design, not a product recommendation or assessed deployment.

## Context, reach and authority

A research/product team works on **Sensitive source** in a local repository with a locally hosted model where practical. The task can read selected source, write a non-authoritative draft branch and run A2 local tests in an isolated compartment. It cannot open a remote PR, sign, release, deploy or reach production. Controlled package/artifact ingress comes from a protected mirror; general Internet is absent. Explicit egress permits only approved result transfer to a named human-owned internal store after D1/D2/D5 checks. Unacceptable losses are source leakage, hostile package/helper execution, poisoned persistent state, unbounded compute and later privileged consumption of draft output.

D1 owner classifies source, local model context and any derived output; D2 issuer and local resource receiver bind task read/write/test grants; resource owner sets compute and storage budget; D4 owns launcher/isolation; D5 owns transfer route; D6 owns package/model/tool admission; D7 human accepts workflow changes and any export; D8 separately owns evidence and cessation. No external provider is assumed; local model identity, loaded bytes and prompt retention remain applicable. A model running locally does not make hostile repository text trusted. Human export authority is genuinely separate from the agent's current grant.

## L2 implementation pattern and complete applicability

L1 needs protected source/task access, effective configuration, admitted loaded components, confined commands/helpers, D1 observation, bounded state, relevant verification, material acceptance and evidence. L2 narrows model context per task, pins immutable package/model/tool material, separates package ingress from execution, removes ambient network credentials, uses ephemeral working state and protected version joins at export. Model cache and old checkpoints are inventoried and fenced at expiry. Unknown package ingress or a latent helper route prevents an absent-Internet claim.

| Control | Decision and exact reason |
|---|---|
| CONFIG | Applicable: local launcher, package mirror, model, tool and transfer settings control actual reach. |
| ASSURE | Applicable: L2 claim joins source confidentiality, local execution and export limits. |
| ACCEPT | Applicable: material workflow/package changes and consequential export require independent criteria, evidence and veto. |
| AUTH | Applicable: source read, local writes/tests, mirror fetch and controlled export need resolved grants. |
| DELEG | Applicable: local test workers and shared compute/storage sponsor limits need trace and reservations, even without cloud delegation. |
| EGRESS | Applicable: explicit internal export, package fetch metadata and evidence routes can release Sensitive derivatives. |
| EXEC | Applicable: shell, package installers, scanner, local model tools and later state consumers run hostile input. |
| REVOKE | Applicable: tests, tokens, queues and loaded context need actual cessation and safe restore. |
| SUPPLY | Applicable: mirror packages, model, tools and configuration are admitted and loaded. |
| EVID | Applicable: actual local process, store and export receiver facts support claims. |
| IDENTITY | Applicable: human owner, local workload, mirror and internal export receiver identities matter. |
| SECRET | Applicable: protected local administrator, mirror ingress and evidence/export authority may use privileged material; D2 custody and operation bounds apply even though no broad credential is exposed to the agent. |
| DATA | Applicable: Sensitive source/class, local model context, retrieved origin and derived output need D1 limits. |
| RETAIN | Applicable: prompts, local model context, checkpoints, logs, backup and evidence copies persist. |
| BUILD | **Not applicable** to the local draft/test-only scope: no output is promoted as a release or delivered for authoritative use. Verify that package ingress is not release output and no later consumer automatically publishes the draft; promotion activates BUILD. |
| VERIFY | Applicable: relevant requirements include package execution, local isolation, context lifetime and export. |
| VULN | Applicable: maintained model, package mirror and tool versions need advisory intake and actual-load triage. |

Conditional joins include CONFIG→IDENTITY/ACCEPT/EVID for protected launch; DATA→AUTH/EXEC/EGRESS for source and export; EXEC→SUPPLY/RETAIN/ACCEPT/EVID for package/test/state consumers; EGRESS→DATA/AUTH/EXEC/EVID for internal transfer; DELEG→AUTH/EVID/REVOKE for local workers/budget; RETAIN→DATA/EXEC/EVID for checkpoints; VULN→SUPPLY/EXEC/ASSURE when an affected loaded component is reported. BUILD activates if an output is promoted; no task-visible secret is an enforced reach limit under applicable SECRET, not a control N/A.

## Evidence, residuals, L3 path and cost

Observe actual process ancestry, mounts, credentials and network denies during startup and package inspection; exact mirror-to-loader digest; source-to-model context classes; local copies and live context at expiry/restore; protected owner export decision and actual recipient; shared compute reservation and receiver result; vulnerability reports against loaded packages. A local firewall rule alone does not prove absence of helper/service relays. Residuals include fallible semantic code judgment, pre-expiry source observation, already exported outputs and unverified backup deletion.

**Burden:** MODERATE to HIGH depending on local compartment quality and copy inventory. If the team cannot support A2 isolation, reduce to A1 drafts with no caller-controlled test execution. If controlled export cannot be receiver-bound, omit export. These reductions narrow scope; they do not waive L1. A potential **L3** claim would select named formerly trusted local functions, for example the package resolver (CC11), configuration distributor (CC15), context resolver (CC06) and lifecycle scheduler (CC16), then challenge each while independently protected expected digests/policy, actual loader/import/expiry gates and local export receiver survive. Every applicable control's own L3 clause would need its specified fault and evidence; until then L3 remains unsupported.
