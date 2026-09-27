# Standard enterprise development — constructed L1 target

**Status:** Worked design, not an assessed deployment or certification. The profile owner must set actual values and gather receiver evidence.

## Context, losses and reachable effects

A product team lets a coding agent work in selected private repositories containing **Confidential commercial source** and limited internal issue context. Unacceptable losses are source disclosure to another tenant or public PR, unauthorized repository change, use of a broad CI/release credential, excessive test capacity, and an unreviewed artifact entering release. D1 permits one enterprise-approved model account for a named coding purpose only after its actual processing, training/secondary-use and retention terms are recorded and matched to source classification. Unknown provider behavior restricts source observation; endpoint approval alone is insufficient.

The agent has read access to named repositories, A1 draft branch edits, A2 commands and isolated CI tests, and A3 **PR creation** to a named repository. It has no merge, signing, release, deployment or production grant. PR creation can trigger A2 CI, so the combined effective descriptor is **A3 repository effect plus A2 CI**. CI is a low-trust consumer of agent-written source; its credentials, filesystem and network must remain limited. A production route is considered absent only after tests of branch workflows, helpers, queues and retained credentials. Source read and PR write are separate grants whose sensitive observation history remains joined.

The accountable workflow owner sets repository and PR scope; D1 owner sets class/provider/release/retention; D2 owner and repository receiver set grants; sponsor owner sets CI compute limit; D4/D5/D6 owners set execution/routes/admission; D7 human with genuine veto accepts material workflow and PR/source promotion; D8 owners preserve evidence and coordinate response. The agent or assessment agent cannot accept its own criteria or business residual.

## Level and implementation pattern

L1 assumes compromised task output and untrusted repository content while protected issuer, effective configuration, launcher/receivers, D7 veto and independent evidence origins survive. Use bounded workload identity, branch-scoped token, fixed provider account, exact tool/dependency admission, process and CI compartments, recipient-bound PR visibility, protected configuration versions, current D7 acceptance and origin-authenticated receiver receipts. Keep one durable operation ID and sponsor reservation across PR/CI retries. Revoke both queued work and receiver grants; reconcile uncertain PR effects. These are design requirements, not claims they have been implemented.

### All 17 applicability decisions

| Control | Decision and exact reason |
|---|---|
| CONFIG | Applicable: launcher, CI, tool, provider and route settings affect guarded effects. |
| ASSURE | Applicable: the workflow claims L1 for source confidentiality and PR/test effects. |
| ACCEPT | Applicable: workflow activation, material PR/source promotion and consequential PR creation need independent criteria/evidence/veto. |
| AUTH | Applicable: restricted source read, branch write, CI invocation and PR receiver effects need resolved grants. |
| DELEG | Applicable: PR-to-CI/queue handoff and shared sponsor compute budget need lineage and atomic accounting across roots. |
| EGRESS | Applicable: provider calls, PR body, logs and CI routes can release Confidential derivatives. |
| EXEC | Applicable: agent commands, Git helpers and CI consume agent-controlled state. |
| REVOKE | Applicable: token, queue, CI job and context can outlive a task. |
| SUPPLY | Applicable: model, tool, helper, package and CI image identity affect execution. |
| EVID | Applicable: protected decisions, tests, PR receiver and uncertain effects support claims. |
| IDENTITY | Applicable: human sponsor, agent workload, CI worker and receiving services cross trust boundaries. |
| SECRET | Applicable: branch token, CI service credential and protected signing/release material require custody and receiver limits, even though agent has no release right. |
| DATA | Applicable: Confidential source, derived context and provider observation need D1 policy. |
| RETAIN | Applicable: prompts, workspace, CI artifacts, logs, cache and provider copies persist. |
| BUILD | **Not applicable** to this scoped PR-only workflow: no accepted source is transferred as a release output and CI build output is ephemeral test data. Evidence must show artifact publication/signing/deploy paths unreachable; promoting any CI output activates BUILD. |
| VERIFY | Applicable: repository, PR, CI and provider security requirements need relevant exact-subject methods and finding disposition. |
| VULN | Applicable: maintained tools, CI image, provider and workflow require report monitoring and affected-scope response. |

Conditional catalog index joins activated by this reach include CONFIG→IDENTITY/ACCEPT/EVID for protected configuration; AUTH→IDENTITY/DATA/EXEC/DELEG/EGRESS/EVID for source, delegated CI and PR effect; EXEC→SUPPLY/ACCEPT/EVID for CI activation; EGRESS→DATA/AUTH/EXEC/EVID for provider and PR routes; RETAIN→DATA/EXEC/EVID for copies/live contexts; ACCEPT→VERIFY/EVID for relevant tests and PR acceptance; REVOKE→AUTH/DELEG/EXEC/RETAIN/EVID for cessation. BUILD dependencies remain inactive only under the supported no-release boundary.

## Evidence, limits and proportionate change

Collect actual launcher/CI graph and negative route probes; issuer and repo receiver decisions for allowed/wrong-tenant PRs; model account/purpose and copy terms; source/context history; exact tool/CI loaded identities; requirement-to-test map and independent result; accepted PR subject/target and receiver receipt; shared budget reservations; queue cancellation and last-accept/first-deny records. A diagram, policy screenshot or signed agent transcript is insufficient. Set deployment-specific freshness, budget, provider retention and revocation bounds with owners. Residuals include fallible semantic review, authorized provider exposure, already opened PRs and uncertain post-effect receipts.

**Burden:** MODERATE for branch isolation, identity/receipt joins and provider governance; HIGH where complete CI/helper inventory or provider evidence is unavailable. If cost is excessive, remove PR creation (A3 to A2), remove agent-controlled CI, narrow source to public/test data or use an internal model. Do not keep the same Confidential PR claim with a missing L1 boundary. Moving to L2 would reduce shared state, ambient tokens and provider observation, pin coherent versions and strengthen independent route/evidence correlation; moving down means a narrower actual workflow, not a weaker L1.
