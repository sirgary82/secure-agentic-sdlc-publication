# Agentic assessment feasibility

This evaluates a future assessment workflow; it does not implement a product, authorize live tests or establish deployment conformance. The frozen [catalog](../controls/CONTROL-CATALOG.md) remains the source of requirements. An automatic syntax result and an authorized security conclusion are different outputs.

## Activity classification

Primary category identifies the part that can produce the stated result. The access and limitations columns preserve human and external dependencies; categories are not a scale of security strength.

| Activity | Primary category | Minimum access / input | Result that can be established; limit |
|---|---|---|---|
| Parse repository configuration | AUTOMATABLE | Read-only exact revision/config artifacts | Syntax and declared settings; not effective runtime precedence or omitted paths |
| Inspect branch protection | AUTOMATABLE | Scoped read API, repository/tenant identity, protected expected policy | Observed settings at a time; API snapshot alone cannot prove every merge/release path |
| Inspect identity policies | AI-ASSISTABLE | Redacted policy export, audience/resource facts, human authority intent | Explain combinations and propose negative cases; validate resolved receiver behavior separately |
| Enumerate agent tools/MCP/plugins | AUTOMATABLE | Protected manifests and runtime/load observations | Known declared/observed inventory; dynamic discovery or provider internals can remain unknown |
| Enumerate complete network routes | EXTERNAL-EVIDENCE-REQUIRED | Runtime/network/relay observations and owner-supplied scope | Actual reachable route evidence; a local config read is not universal absence evidence |
| Compare admitted and loaded identities | AUTOMATABLE | Protected expected digest/config plus independent actual-load evidence | Exact equality for visible identity; neither semantic safety nor hidden provider loading |
| Inspect CI workflow reach | AI-ASSISTABLE | Source, CI settings, tokens' effective scopes, triggers/caches/runner facts | Candidate delayed paths and capability classification for human validation; no implicit permission to run CI |
| Detect possible credentials | AI-ASSISTABLE | Authorized isolated read/scan of scoped content | Candidate exposures; false positives/negatives and receiver authority need confirmation. Never collect root keys merely to prove presence |
| Inspect evidence freshness | AUTOMATABLE | Authenticated timestamps, version/event bindings, trusted time assumptions | Expiry/invalidation comparisons; cannot authenticate a self-declared timestamp by parsing it |
| Execute negative tests | AUTOMATABLE | Separate explicit test grant, isolated test target, bounded budget, cleanup/fence | Exact observed denial/allowed counterpart for that route; read access never implies test authority |
| Judge relevant semantic verification coverage | HUMAN-JUDGMENT-REQUIRED | Authoritative requirements, threats, actual methods/results, subject and exclusions | Accountable adequacy judgment assisted by analysis; another model's agreement is not independent proof |
| Accept residual business risk | HUMAN-JUDGMENT-REQUIRED | Named risk/resource/data owners and bounded consequence scope | Authorized decision with expiry; cannot waive an applicable boundary and retain the same property |
| Judge approval mandate and competence | HUMAN-JUDGMENT-REQUIRED | Organizational authority evidence, protected presentation, role/separation facts | Actual mandate and competence assessment; directory group membership alone is insufficient |
| Obtain provider internal processing/deletion facts | EXTERNAL-EVIDENCE-REQUIRED | Qualified provider attestations/contract scope and observations where available | Only supplied, relevant provider facts; opacity stays unknown and may block sensitive use |
| Decide adequacy of provider contractual evidence | HUMAN-JUDGMENT-REQUIRED | Actual contract/attestation scope, provider evidence, data purpose and loss assumptions | Qualified determination of support/limits; an endpoint approval or generic terms label does not establish disposal |
| Render findings and trace dependencies | AUTOMATABLE | Validated scoped instance and exact catalog revision | Faithful projection with failed/unknown material predicates preserved; summary cannot broaden verdicts |
| Propose remediation | AI-ASSISTABLE | Scoped gaps and normative requirements | Recommendations only; implementation, credential elevation and changed production state need separate authority |

## Access is separately granted

- **READ ACCESS:** exact repositories, versions, settings and metadata needed for a declared predicate; data-owner permission includes evidence handling.
- **TEST AUTHORITY:** explicit actions, safe targets, permitted disruption, concurrency/spend, time window and stop/fence behavior. Isolate hostile test content. No implicit production exploitation rights.
- **EVIDENCE ACCESS:** minimum raw observations and protected storage needed for acceptance, with actual recipient, retention and onward-use restrictions. Store sensitive raw evidence separately from broad reports.
- **API ACCESS:** audience/resource-bound read or narrowly bounded test credentials. Discovery APIs may reveal sensitive topology and count against limits.
- **HUMAN INPUT:** scope/losses, classifications, acceptable effects, threat model, target assurance, substantive decisions and residual risk. Generated proposals are not those decisions.

The assessor must not automatically receive management-plane credentials, production write/deploy authority, global secrets, signing keys, policy-edit rights, privilege to disable logging, or permission to approve its own findings. Permission to observe a system is not permission to change it. A tool named read or scanner can still reach executable or consequential paths; classify its effective capability.

## Trustworthy machine assistance

Bind findings to exact control/predicate/evidence requirement and actual resource/version, observation origin, current assumptions and invalidators. Retain raw result and gap rather than replacing them with a confidence percentage. Reuse evidence only when the predicate, scope, subject, time and independence requirements match. Reject unsupported dependent transitions instead of silently converting unknown to pass.

Machine parsing and schema checks cannot decide whether the scope omits a secret relay, whether provider assertions are true, whether a witness shares a hidden administrator, or whether a semantic requirement has sufficient tests. Those facts need independent evidence and accountable judgment. See the [assessor threat model](ASSESSMENT-AGENT-THREAT-MODEL.md).
