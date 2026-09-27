# Freeze the bounded v0.1 architecture proposal

**Recommendation:** the v0.1 architecture is ready for human freeze review. A–F resolve the conceptual choices, assign the required decisions and expose no unresolved structural gap in the bounded challenge. This recommendation preserves all eight constitutional principles, seven peer domains with historical IDs, and the lifecycle, capability and assurance axes. It supplies review candidates; it does not adopt canonical changes, authorize Wave 2, certify a deployment or establish current production effectiveness. Analysis is dated 2026-09-27 and reuses the evidence cutoff of **2026-09-26 UTC**. Architectural rules below are framework recommendations; executed synthetic results and unperformed deployment work are identified separately.

## 1. Final recommended domain taxonomy

Adopt **D1 Code & Data; D2 Identity, Authorization & Delegation; D4 Execution Environment; D5 Network & Communications; D6 Software & Agentic Supply Chain; D7 Verification & Assurance; D8 Evidence, Response & Recovery**. Retire D3 as a peer while preserving its historical ID and distributing every duty. Do not renumber the remaining domains. An optional orchestration view renders the same mandatory assessment record; omitting that view cannot remove an obligation.

[E's comparison](E-taxonomy-bakeoff.md) tested seven against a strong eight-domain alternative in which D3 owned a specific workflow-composition decision. Both covered the fixed six-component, twelve-responsibility inventory and the sixteen families, seven invariants and twelve F2 cases. Seven avoids a separate topic-based partition of existing acceptance and configuration decisions. This is an architectural preference supported by bounded coverage, not measured superiority in assessor usability or security.

## 2. Domain definitions and ownership boundaries

| ID and final name | Accountable decisions and boundary |
|---|---|
| D1 Code & Data | Classification, authorized observation, provider exposure, retention, release and declassification, including derived outputs, names, metadata and evidence. D2/D4/D5 implement the relevant limits. |
| D2 Identity, Authorization & Delegation | Human/workload/session identity, credential custody, task and target authorization, grant derivation/combination, revocation and budget policy. Named resource/sponsor owners set loss-relevant budget scopes and limits. Identity alone grants no task mandate. |
| D4 Execution Environment | Desired execution configuration, declared-versus-observed topology/capability, actual loading, dispatch, confinement, state import, scheduling and accounting. Admitted material still receives only justified execution authority. |
| D5 Network & Communications | Direct/transitive transport, service routes and actual recipients, using D1 release policy and D2 grants. An allowed host cannot stand for every tenant or resource there. |
| D6 Software & Agentic Supply Chain | Material/component admission for a declared role; source/build/transfer lineage; model/configuration, tool, skill, plugin, hook and dependency identity; changed-material revalidation. Admission does not establish safe semantics or actual loaded state. |
| D7 Verification & Assurance | Material criteria, evidence sufficiency, predicate-specific independence and scoped claims. Assembled-workflow acceptance is a distinct decision from source/artifact acceptance and consequential-effect acceptance. |
| D8 Evidence, Response & Recovery | Separately accountable evidence and response/recovery roles: protected observations and their joins; coordinated cessation, closure and trusted recovery. Actual revocation, containment, route blocking and quarantine remain with their enforcers. |

Each distinct decision has **one accountable owner**, with explicit implementing and evidence roles. A named workflow owner maintains the complete joined assessment record and its handoffs. That owner cannot override another owner's data, grant, budget or acceptance decision. Shared personnel or infrastructure are acceptable only within the required independence assumptions. D6 admission, D4 loaded-state observation and D7 composition acceptance are distinct dependencies, not permission to execute before acceptance. Staging, inspection and installation are themselves constrained; D7 acceptance gates workflow activation/material changes, and D4 preserves accepted loaded-state expectations through use. D2 budget policy, D4 accounting and D8 observed use likewise remain separate decisions even in one product. [D representation](D-assurance-profiles.md), [E owner key](E-taxonomy-bakeoff.md).

The original-domain disposition is explicit: keep/clarify D1 and D5; rename/refine D2; remove D3 as peer and merge its duties; expand D4; merge D3 material admission into D6; clarify D7 composition acceptance; rename D8 and separate evidence from response responsibilities. D3's data/routes go to D1/D5, grants/budgets to D2, configuration/topology/loading/accounting to D4, materials to D6, acceptance to D7, and evidence/cessation to D8. The [full D1–D8 rationale](E-taxonomy-bakeoff.md#4-preserve-ids-and-make-every-removal-explicit) governs migration.

## 3. Cross-cutting concepts

Keep authority, data flow, provenance, policy integrity, acceptance, failure handling and recovery cross-cutting. Do not create separate secrets, approval, governance or orchestration scores. The common record joins losses, scope, grants, effective configuration, routes, owners, predicates, witnesses, failure states, residuals and invalidating changes. Protect policy values through their actual loading and use; neither a diagram nor a signed manifest is enforcement.

Preserve the constitution's eight principles: secure foundations first; intent is not authorization; assume agent compromise; boundaries outside the model; least capability; verify at execution; independent assurance; evidence over policy statements. Composition, failure and recovery become an explicit design rule implementing those principles, without adding a ninth. Prior work supplies inherited practices and evidence within its scope, not validation of this taxonomy. [Constitution candidate](proposed-framework/FRAMEWORK.md), [Wave 1 synthesis](../wave1/SYNTHESIS.md).

## 4. Final lifecycle model

Retain **Plan → Design → Build → Test → Deploy → Maintain** as iterative, non-exclusive navigation. Domains apply wherever their capability or dependency exists. Activation, configuration, update, delegation, restore, revocation and retirement are operational transitions assessed throughout those stages, alongside admission, execution, acceptance and retained-state handoff. They are not a fourth axis or a replacement development method.

For each material transition identify actor, actual subject/target, grant, preconditions, enforcer, witness, failure action and receiving owner. Initialization before consent, background discovery, denied consent, queues, retries and post-session work stay in scope. A lifecycle tag cannot waive a boundary needed by the claim. [C path inventory](C-effective-execution-boundary.md), [lifecycle candidate](proposed-framework/framework/lifecycle.md).

## 5. Final capability model

Retain A0 Assist, A1 Modify, A2 Execute and A3 Act as summaries of the **effective exposed interface and reachable effects under existing authority**. The descriptor records read/write/execute/effect targets; credentials and broker operations; data and recipients; grants/delegates; state and consumers; duration/budgets; acceptance gates and unresolved paths. The maximum label neither grants lower operations nor implies production authority or an ordinal risk score.

Bounded retrieval and predeclared model-provider exposure can be A0, with confidentiality obligations intact. Local non-authoritative draft changes are A1. Caller-controlled executable behavior and test workloads are A2. PR creation, selected publication and consequential commitments are A3. Opening a scoped PR plus isolated CI is **A3 repository effect plus A2 CI**, without production authority when release requires a genuinely new grant. Compute dollars within a predeclared execution contract are incidental budgeted A2 consumption; selecting purchases or new financial/resource commitments is A3. [A](A-authority-model.md), [D profiles](D-assurance-profiles.md).

Follow automatic, controllable and delayed paths through helpers, services, credentials, artifacts, caches and delegates. Standing automated acceptance leaves permitted consequential effects reachable A3. Stop current-grant propagation only where separately held authority introduces a genuinely new grant unavailable through existing rights: the initiator cannot bypass, impersonate or rewrite the gate, or satisfy material predicates solely through its unsupported claims. The gate must use authoritative facts, independent required evidence, real veto, use binding and route coverage. Receiving-system duties, persuasion and harmful accepted semantics remain in the assessment.

## 6. Final assurance model

**L1 Baseline** establishes a credible conventional Secure SDLC for the scoped workflow and every boundary and evidence dependency relied upon against hostile agent output and enabled untrusted execution. Essential isolation, authorization, consumer coverage and independent acceptance cannot first become mandatory at L2. Missing protection requires restricting the path or withholding the claim.

**L2 Hardened** inherits L1, materially reduces exposed data, ambient/standing authority and shared state, and improves coherent enforcement, revalidation and evidence correlation. **L3 High Assurance** inherits L2 and states an explicit stronger compromise/failure model with a supported argument and deeper independently challenged evidence. It names surviving roots and residual effects; it does not promise resistance to every simultaneous administrator compromise. [D's three profiles](D-assurance-profiles.md) demonstrate these cumulative differences for sensitive repository work, Restricted delivery and autonomous PR/low-trust CI.

Compare levels for the same scoped claim. Separate protection strength from confidence in that protection; either can improve, but neither compensates for a failed mandatory property. Release scope needs authentic accepted-source/output/process linkage already at L1. Configuration or interpreted delivery uses a transfer/content analogue without inventing a compilation step. No numerical equivalence with SLSA, ASVS, SAMM, OSPS or SSDF follows, and no fourth axis is introduced.

## 7. Authority and delegation model

Use a minimal **grant**, a typed **authority graph** and **aggregate budgets**. Distinguish derivation, invocation, trigger, data/state and independent-authorization edges. Credentials, human presence, tool registration and model intent are not task authority. An operation requires authentic actor/grant binding, the conjunction of root and every inherited restriction, current resource/data policy, required acceptance and admitted budget capacity. Child attenuation covers permitted trace/history, recipients, resources, validity, delegation and separation conditions, not only verbs. [A rules and records](A-authority-model.md).

A genuinely independent grant remains separate. Reparenting, token exchange, new sessions and snapshot restore cannot erase history or charges. Unrelated grants cannot be unioned into an otherwise forbidden operation without explicit combination authority. Sensitive reads constrain outputs of the same compromise unit across grants; creator control relationships constrain later acceptance even through another account.

Apply loss-relevant service/sponsor/tenant/time-window budgets across descendants **and separate roots**. Reserve all applicable quantities atomically, or through durable non-overlapping escrow, before admission. Preserve `settled use + outstanding reservations ≤ limit`; use durable operation identities, idempotency and receiver fencing. Unknown outcomes retain reservations until authoritative reconciliation. Expiry or cancellation alone cannot justify refund while a late effect remains possible.

Revocation withdraws future authority; termination stops execution. Account separately for descendants, exchanged tokens, queues, leases, cached decisions and retained state. Explicit preauthorized bounded continuation may last within a declared lease; unavailable mandatory authorization blocks new effects. Completed disclosure, publication and spent resources remain residual facts. New recovery authority follows independent reassessment and preserves history. Deployment must establish actual propagation and cessation bounds; the architecture supplies no universal instantaneous cancellation guarantee.

## 8. Effective execution boundary model

The **execution-path assessment scope** is the graph of reachable consumers and effects. The **effective execution boundary** is the composed externally enforced limits across that scope for a named grant, configuration, adversary, trusted base and operational lifetime. The graph itself contains nothing. Separate compartments and narrow handoffs can implement the limits; one giant sandbox is unnecessary and can combine excessive privilege. [C definition](C-effective-execution-boundary.md).

Include shell, Git discovery/configuration/helpers, package installers, builds, scanners/evaluators, CI, stores, signing/deployment, MCP, brokers, internal relays, external recipients and future consumers of state. Record execution/spawning, credentials, egress, persistence, policy, owner, witness and failure behavior at each material edge. An admitted hostile sample remains confined from scanner management. Required evidence must join requested → resolved → materialized → loaded subject through actual use.

Classify relevant routes as existing authority, genuinely new authorization, prohibited by an identified enforcer, or unknown/unsupported. Unknown consequential paths cannot support absent-capability claims. Restrict, remove or withhold dependent claims where coverage is unsupported. This is a bounded coverage argument, not universal reachability analysis over arbitrary programs.

## 9. Acceptance and independence model

A predicate is material if its falsehood, missing evidence or unauthorized waiver could change acceptance or permit a named loss. Protect authority, criteria, execution and observations for **each material predicate** against the declared compromise. Organizational and statistical reasoning independence are additional, distinct questions. Different model/provider names or fresh contexts do not prove independent errors; an authentic signed executor statement can still be false. [B decisions B1–B6](B-acceptance-independence.md).

Distinguish precise invariants, bounded observations, semantic judgments and authority decisions. A matching digest can support exact identity under trusted inputs; passing tests or a clean scan supports only the declared tested scope. Qualified humans with actual decision authority are the default for material consequential acceptance. Independently governed automation is possible for bounded routine classes with protected criteria, evidence and veto, while retaining their effective A3 reach.

Approval binds actual subject, action, target, recipient and effect through use. Record policy, mutable preconditions, evidence freshness, current revocation and replay rules. Immutable custody or supported compare-and-act must close the check/use gap, including queues and handoffs. Dynamic outputs need actual-result acceptance or a justified constrained-generation contract; approving inputs alone does not approve arbitrary outputs. Preserve satisfied, failed, unknown and authorized exception separately. Exceptions cannot waive boundaries required by the claim; missing mandatory evidence blocks the dependent transition while existing service follows its separately authorized safe-operation plan.

## 10. Security property, enforcement and evidence

The [proposed schema](proposed-framework/controls/control-schema.yaml) is copied byte-identically from the validated [fragment](control-schema-fragment.yaml). It is JSON Schema Draft 2020-12 expressed in YAML, replacing the canonical example-record shape only if humans later adopt it. Its example collection remains empty; no new control is populated.

`property` defines outcome, scope, losses, adversary, trusted base, material predicates and residuals. `enforcement` defines owners, guarded transitions, authoritative inputs, bypass assumptions, failure/recovery and exceptions. `evidence` defines producer, consumer, observation origin, compromise independence, coverage, procedure, acceptance rule, binding, freshness and retention. Evidence objects are **requirements, not completed observations**. `bindings`, `ownership`, `applicability`, cumulative `assurance` and qualified `references` preserve their joins. [D schema semantics](D-assurance-profiles.md).

The shape checker accepted two valid shapes and rejected fourteen invalid shapes. It cannot establish unique/resolved predicate/evidence references, genuine role separation, complete route coverage, correct applicability, sufficient procedures, cumulative strengthening or truth. Semantic review must authenticate references, reject circular self-attestation, evaluate actual outcomes and ensure that exclusions disclose retained harmful reach. A populated record is no evidence certificate.

## 11. Adversarial validation results

[F](F-adversarial-validation.md) maps five manual end-to-end attacks—background discovery, allowed-host disclosure, loaded-material substitution, aggregate delegated authority, and poisoned review with later privileged CI—to property, owner, enforcer, evidence, failure and recovery. Each has a useful allowed control and an inadequate alternative; none identified a missing structural decision. These are constructed traces, not observed product denials.

The [executed synthetic model](validation/composition_model_results.json) covers **11 paired families**, all **six interleavings per design** for two check/apply pairs, and **three additional allowed controls**. The weak race violates its limit in **four of six** schedules. Atomic primitives, receiver identity, durable history/idempotency and fencing are model assumptions. The results do not validate distributed concurrency implementations, clocks, real loaders or semantic derivation. **Zero product runtime tests were performed.**

The [artifact audit](validation/audit_artifacts.py) passed against the [input manifest](INPUT-MANIFEST.json): **62 baseline files unchanged**, all required outputs present, 15 Markdown files and 143 local links checked, with no errors. It checks artifact completeness, registered references and output scope; it does not validate deployed security properties.

## 12. Remaining limitations and older-question disposition

The user's bounded architecture-freeze criterion supersedes the earlier plan's requirement to finish runtime fixtures before drafting. [OPEN-QUESTIONS](../wave1/OPEN-QUESTIONS.md) remains unchanged historical planning evidence. Conceptual closure does not convert its unperformed experiments into completed work.

| Older question | Final disposition in this pass |
|---|---|
| Q1 authority/delegation | Conceptual semantics resolved by A; selected transitions exercised synthetically by F. Actual multi-service attenuation, revocation and timing fixtures remain unperformed. |
| Q2 acceptance/independence | Resolved by B's predicate, authority and custody model. Product races, reviewer interfaces and effectiveness remain untested. |
| Q3 execution coverage | Resolved by C's finite scope/coverage rules and restrictions. Actual loaders, relays, fallbacks and runtime route fixtures remain unperformed. |
| Q4 assurance | Resolved by D's cumulative profiles and single applicability rule. Product evidence, loss limits and numerical timing thresholds remain deployment-specific. |
| Q5 taxonomy | Resolved by E's equal-example ownership comparison and F's integration challenge. General usability and universal completeness are not established. |
| Q6 evidence/confidentiality | Baseline obligations are mandatory and represented in B/C/D; dependent claims need surviving witnesses and supported release restrictions. Runtime fixtures remain unperformed. Advanced propagation and quantitative-review claims remain withheld. |
| Q7 source precision | Exact mappings/status claims depending on unresolved sources remain withheld or qualified as before; no new source audit was performed. |
| Q8 residual evidence | Optional, non-gating work was not performed. A later material counterexample reopens only the affected assumption. |

Preserve the [reconciliation limitations](../wave1/EVIDENCE-RECONCILIATION.md) and [mapping qualifications](../../../mappings/related-work.md): unarchived rolling sources, uninspected full 800-53 5.2.0 catalog, inaccessible report bodies, unresolved vendor patch/range and rollout corroboration, platform presence/telemetry scope differences and unsupported quantitative generalizations. No deployment certification or current product effectiveness follows. Correct provenance, exact authority and independent judgment can still accept harmful semantics. Neither complete semantic DLP, arbitrary-program safety nor all-trust-root compromise resistance is claimed.

## 13. Freeze decision

READY_TO_FREEZE_V0.1_ARCHITECTURE

The bounded criterion is met: major properties have owners; authority, indirect/delayed effects and acceptance can be represented; enforcement and evidence obligations are explicit; levels differ materially; and the composed challenge found no unresolved architecture-changing gap. Relative to Wave 1, the seven-domain proposal now has an explicit comparison, authority/acceptance semantics, defined execution-boundary terminology, three calibrated profiles, a proposed record schema and bounded adversarial checks. Its runtime and source limitations remain visible.

The seven files under [proposed-framework](proposed-framework/FRAMEWORK.md) are human-review candidates. Canonical and prior research inputs remain protected. Human architecture adoption and separate Wave 2 authorization are required before the [future drafting plan](WAVE2-PLAN.md) starts. Reopen a decision for a concrete unowned material predicate, unsupported mandatory custody path, creator-authorized exception, or inconsistent reach/accounting rule; useful implementation research alone does not reverse architecture readiness.
