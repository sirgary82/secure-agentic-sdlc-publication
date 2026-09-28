# Golden control milestone decision

**Decision: GOLDEN_CONTROLS_APPROVED**

**Authority:** Astra, Wave 2 lead and final technical reviewer. **Date:** 2026-09-27.

This decision approves eight golden control candidates as the completed first Wave 2 milestone. It approves their technical contracts, granularity, evidence requirements and use of the frozen schema. The YAML records retain `status: proposed`: this milestone does not adopt a full catalog, release the framework, or establish deployment conformance. Work stops at this milestone.

The architecture baseline is commit `7f57d0e39e3c3336e796558d5edc14c67f35941b`. The seven domains, authority/delegation model, A0–A3, L1–L3, Effective Execution Boundary, predicate-specific independence and property/enforcement/evidence representation remain unchanged. No architecture-change proposal was needed.

## Approved family map and golden selection

The [family map](../../../controls/CONTROL-FAMILY-MAP.md) retains all sixteen W1-C families and the historical reverse mapping of fifty original candidates. No merge or expansion is justified by this sample. C01's D4 stewardship concerns effective configuration and topology; substantive policy owners keep their decisions, and D7 accepts composition. C04 and C10 are mixed conventional/agentic families: delegation, resource accounting and material integrity have established predecessors.

The required six controls are joined by revocation and evidence controls. These two exercise distributed closure, recovery, observation truth, privacy and missing-evidence behavior. C13 remains a distinct family and an explicit consequential-use interface in the selected controls; it is not a ninth record. D1 retains release/declassification ownership within the D5 egress control. D3 remains retired/reserved, with D4–D8 unchanged.

| Golden control | Primary owner / family | Astra disposition and security contract |
|---|---|---|
| [SASDLC-AUTH-001](../../../controls/golden/authorization.yaml) | D2 / W1-C03 | **Approve.** Resolve actual operation, resource, recipient and current authority through use across every enabled direct or indirect route. |
| [SASDLC-EXEC-001](../../../controls/golden/execution.yaml) | D4 / W1-C08 | **Approve.** External limits cover actual helpers, discovery, installation, scanners, relays, queues and later state consumers; failed required confinement prevents the dependent transition. |
| [SASDLC-EGRESS-001](../../../controls/golden/egress.yaml) | D5 / W1-C07; D1 release policy | **Approve.** Enforce release against actual recipient, resource and visibility through delivery, preserving sensitive observation history across grants and sessions. |
| [SASDLC-SUPPLY-001](../../../controls/golden/supply-chain.yaml) | D6 / W1-C10 | **Approve.** Join admitted, resolved, materialized and loaded identity through use; separate identity from authority, composition acceptance and semantic safety. |
| [SASDLC-ACCEPT-001](../../../controls/golden/acceptance.yaml) | D7 / W1-C12 | **Approve.** Protect criteria, relevant observations and veto for each material predicate, then bind acceptance to actual use. |
| [SASDLC-DELEG-001](../../../controls/golden/delegation.yaml) | D2 / W1-C04 | **Approve.** Conjoin inherited and combination restrictions; reserve shared capacity across descendants and separate roots; preserve charges and uncertain outcomes through retries and recovery. |
| [SASDLC-REVOKE-001](../../../controls/golden/revocation.yaml) | D8 response / W1-C15 | **Approve.** Establish distinct grant, token, process, queue, lease, state and receiver outcomes; gate trusted restoration on separate authority and preserved history. |
| [SASDLC-EVID-001](../../../controls/golden/telemetry.yaml) | D8 evidence / W1-C14 | **Approve.** Join requested, authorized and independently observed actual effects with explicit gaps; protect evidence-dependent admission without pretending later receipts prevent earlier effects. |

DELEG's three predicates jointly determine aggregate admission. REVOKE's three predicates govern cessation and trusted resumption. Their separate substantive owners and observations remain explicit. They are acceptable golden examples; a future catalog can split them if a distinct assessment boundary justifies it. This approval does not commit to one control per family.

## Review process and corrections

Luna retrieved and qualified primary evidence and performed mechanical validation. Sol drafted the family map, records and human rendering. Astra reviewed each full control, adjudicated difficult ownership, scope and assurance questions, and reviewed revised semantics. A second Astra reviewer challenged all eight against concrete attacks. Multiple agents in this drafting process are not evidence of deployment independence or statistically independent reasoning.

The [adversarial review](GOLDEN-CONTROL-ADVERSARIAL-REVIEW.md) records the findings, resolutions and reviewed YAML hashes. Material corrections included:

- Removing a weak acceptance formulation that could leave both criteria and observations creator-controlled while only the approving identity was separate.
- Keeping every required boundary at L1, making L2 changes observable, and naming concrete stronger L3 compromise/failure cases with surviving enforcement roots.
- Preserving sensitive observation history across queued release and grant/session changes, with recipient visibility and membership checked through use.
- Distinguishing receiver fencing from process termination and bounding continuing compute after supervisor compromise.
- Preventing a genuine receipt for an unrelated effect from proving that a required local test ran.
- Preserving aggregate charges through independent roots, uncertain outcomes, retained storage and time-window changes.
- Repairing YAML prose lists that were syntactically valid but split complete requirements at unquoted commas.

No remaining issue in this bounded review requires changing the frozen architecture.

## Evidence and adversarial results

The [evidence report](GOLDEN-CONTROL-EVIDENCE.md) records primary-source versions/dates, locators, existing source IDs and limitations. It reuses existing primary sources and adds no bibliography entries. The nineteen source references in the final YAML resolve to the existing register. The report separates source findings from framework-derived rules: neither RFC 8693 nor the other selected sources directly specifies the complete cross-root budget protocol; SLSA does not prove semantic safety; NIST audit controls do not establish truthful, complete actual-effect observation.

Eight constructed manual traces cover all five mandatory end-to-end scenarios, with one principal bypass attempt per control, useful permitted counterparts, weak alternatives, ownership, required witnesses, failure/recovery and residuals. Under the stated contracts and trusted-base assumptions, forbidden effects require denial, restriction, explicit unknown status or protected reauthorization. The scenarios are contractual challenges, not observed product denials.

The unchanged Wave 1.5 finite-model regression also passed: eleven paired reference families, three additional permitted controls, and six schedules per race design; the weak check/reserve alternative violates its limit in four schedules. This is reused synthetic evidence for selected binding, accounting and revocation rules. It does not validate real distributed concurrency, the new L3 compromise cases, provider behavior or runtime enforcement. **Zero product runtime tests were performed.**

## Schema and readability decision

Retain the rich frozen schema for these candidates. The [schema review](../../../controls/GOLDEN-CONTROL-SCHEMA-REVIEW.md) records per-control field experience and actual metrics: 1,533 YAML lines, fifteen required top-level members per control, and 132–163 recursively required member occurrences per record. The eight records contain nineteen material predicates and eighteen evidence requirements.

The schema forced useful decisions about scope, trust, ownership, binding, freshness and failure. It also repeats scope, outcomes and ownership and requires conventions beyond JSON Schema for references. It is practical for careful expert authoring with validation and a [concise reading copy](../../../controls/golden/GOLDEN-CONTROLS.md); this desk review is not a measured human usability study.

Keep normative security properties, enforcement contracts and evidence requirements in the control. Actual principals, settings, deadlines, budgets, observations and pass/fail results belong in a deployment assessment. Those values were not invented to fill the schema. Typed dependency/evidence joins and a separate assessment-instance format are recommendations for an explicit future version decision. **No schema change was applied.**

## Validation and scope preservation

The reproducible [validator](validation/validate_golden.py) and its [final results](validation/results.json) check required outputs, all eight records against the frozen JSON Schema, IDs and reciprocal predicate/evidence references, family/source references, local Markdown links, reviewed snapshots, baseline preservation and the empty main catalog. The existing Wave 1.5 schema shape tests remain part of validation. Structural results complement the semantic and adversarial reviews; they cannot prove independent authority, complete route coverage or actual security outcomes.

All eighty-four tracked baseline files remain byte-identical, including the canonical architecture, rich schema, source register, mappings, Wave 1/Wave 1.5 research and main catalog. Only the milestone outputs and supporting validator/results were added. The earlier research retains its phase-specific status and original hypotheses as provenance.

## Limits and next review boundary

Deployment owners must supply the common C01/C16 record and every applicable prerequisite. These eight files do not themselves implement identity custody, data classification, production isolation or the other retained families. Missing mandatory protection cannot earn positive conformity by relabeling the claim; restrict the path or record the property as unestablished.

Real loader/recipient custody, distributed accounting, cessation bounds, independent observations, human review effectiveness and stronger compromise scenarios still need implementation evidence. Opaque remote services may support only narrower externally enforced properties. Correct authority, identity and independent review can still accept harmful semantics; arbitrary-program safety, universal semantic non-disclosure and compromise of all trust roots remain outside the claims.

Human review can now assess these eight candidates, their rendering and the schema recommendations before authorizing broader catalog generation. **No full control catalog has been generated.**
