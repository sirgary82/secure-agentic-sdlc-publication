# Architecture evolution findings

Source: `8dbb3d66cb292b937f1c824d45258d7e5b66c632` throughout. **No demonstrated frozen architecture or control defect.** Two new validator limitations are reproducible. They do not show an unsafe deployment satisfying the frozen requirements.

## Register

| ID | Finding | Primary classification | Disposition | Release relevance |
|---|---|---|---|---|
| AE-001 | Contradictory L3 survivor can pass assessment validation | ASSESSMENT_OR_TOOLING_CHANGE | DEVELOP_PROPOSAL | Correct before relying on validator acceptance as evidence of L3 record coherence |
| AE-002 | Empty parsed predicate/evidence joins pass authoring validation | ASSESSMENT_OR_TOOLING_CHANGE | DEVELOP_PROPOSAL | Correct before using validator as complete authoring-reference gate |
| AE-003 | Explicit workflow fault-envelope view | ARCHITECTURE_EXTENSION_OPPORTUNITY | DEFER | Useful assessment view; no architecture successor justified yet |
| AE-004 | Typed references and conditional joins | SCHEMA_OR_REPRESENTATION_CHANGE | DEFER | Existing semantics largely covered; migration optional |
| AE-005 | Assessment authoring and reading burden | ASSESSMENT_OR_TOOLING_CHANGE | DEVELOP_PROPOSAL | Improve workflow and reproducibility without weakening required facts |
| AE-006 | Fencing versus settlement explanation | EXPLANATORY_OR_EDITORIAL_CHANGE | DEVELOP_PROPOSAL | Clarify before presenting isolated short settlement rules |
| AE-007 | Separate normative requirements and actual assessment facts | ALREADY_COVERED_OR_UNSUPPORTED | ALREADY_ADDRESSED | Wave 3 already implements the proposed separation |
| AE-008 | New domain, axis or lifecycle stage for composed agent workflows | ALREADY_COVERED_OR_UNSUPPORTED | REJECT | No demonstrated missing ownership or security dimension |
| AE-009 | Deployment, semantic and empirical usability limits | EVIDENCE_LIMITATION | DEFER | Block unsupported deployment claims, not a bounded research release |

`DEVELOP_PROPOSAL` means prepare a later decision package, not adopt or implement a correction here. Findings at different layers are deliberately separate from repository version decisions.

## AE-001 — Contradictory L3 survivor accepted

**Problem and reader:** an assessor or downstream rendering tool can receive a validator-clean supported L3 challenge whose named survivor is globally declared compromised. This is a consistency omission in the draft assessor, not permission in the framework.

**Exact evidence:** [validator](../../../assessment/validate_instance.py), lines 500–558, validates a challenge's own compromised function against its survivor list and validates evidence observers against global/common-root compromise. It does not reject a declared survivor's intersection with `actual_scope.compromised_functions`. [Schema](../../../assessment/assessment-schema.yaml), `actual_scope` and `l3_challenges`, can represent both facts. The existing test helper `supported_config_l3_fixture()` supplies the positive case. [Probe results](experiments/probe-results.json) reproduce:

- Positive: the existing synthetic CONFIG challenge, 0 errors.
- Adverse: append its survivor `survivor-protected-configuration-source` to global compromised functions, preserving the same supported challenge and test record, **0 errors**.
- Boundary: mark actual observer `obs-issuer` compromised instead, **7 errors**. Existing observation checks do work.

**Scope of success:** CONFIG's **challenge record** says SUPPORTED. The whole-workflow claim remains PARTIALLY SUPPORTED. This is not a demonstrated fully supported L3 workflow bypass, real exploitation or a false production attestation. The inconsistency itself is sufficient to justify a draft-tool correction.

**Strongest existing answer:** [assurance](../../../framework/assurance-levels.md), “Cumulative levels”; [threat model](../../../framework/threat-model.md), “Required threat record”; ASSURE-P1/P2 and CONFIG's L3 contract require actual surviving roots under one stated scope. The [assessment guide](../../../assessment/ASSESSMENT-GUIDE.md), “Purpose and scope checks,” also expressly requires them. The unsafe inference violates those requirements.

**Smallest response:** propose rejecting a supported challenge when any required survivor is compromised in that same declared scope. Extend review to common-root affected functions and bind survivors to the actual enforcement/observation functions they protect. Test valid single-fault alternatives as well as contradictions; do not assume all per-control faults occur simultaneously. Keeping current is acceptable only with explicit manual verification and no completeness claim for this check.

**Benefit, cost and uncertainty:** catches a mechanically expressible contradiction; existing inconsistent instances would fail a corrected validator. No normative catalog, domains, dependencies or mappings need change. A richer scenario reference may affect assessment format later (AE-003), but is not necessary to reject this exact global contradiction. Actual independence still needs external evidence. This blocks a claim that present validator acceptance establishes L3 coherence; it does not block releasing the frozen framework with that limitation explicit.

## AE-002 — Comma-only evidence links parse away

**Problem and reader:** a future control author can supply nonempty YAML strings whose parsed reference sets are empty. Shape and reciprocal-reference validation then accept an unlinked predicate/evidence pair.

**Exact evidence:** [control schema](../../../controls/control-schema.yaml), `$defs.property.predicates.evidence_refs` and `$defs.evidence_requirement.supports`; [catalog validator](../../../controls/validation/validate_catalog.py), `split_ids` at lines 217–225 and reciprocity checks around 439–479. The isolated probe changes only temporary CONFIG fields, leaving every frozen file untouched:

- Positive: unchanged catalog, status pass, 0 issues.
- Adverse: each CONFIG predicate `evidence_refs: [' , ']` and each CONFIG evidence `supports: ' , '`; status **pass**, 0 issues.
- Boundary: a nonempty unknown ID `DOES-NOT-EXIST` is rejected with **4 issues**.

**Strongest existing answer:** the current frozen records have real resolved links, and snapshot hashes reject any such mutation of the frozen artifact. The probe deliberately uses `--skip-baseline` semantics to test authoring validation; it does not bypass freeze integrity. The architecture requires evidence for every relied-on material predicate. The empty-link object cannot establish that property simply because the authoring tool accepts it.

**Smallest response:** propose parsed-cardinality checks and rejection of empty/whitespace-only tokens where required, alongside existing local-ID/reciprocity checks and positive tests. Keeping current requires manually checking parsed nonempty sets for new authoring. Native arrays (AE-004) are an alternative, but neither necessary nor sufficient without semantic checks.

**Benefit, cost and uncertainty:** a small validator correction closes the demonstrated authoring hole without changing the normative schema or accepted catalog bytes. Incorrect future inputs become invalid; valid current records remain valid. No architecture, control or mapping successor is needed. Fix before advertising a complete reference-integrity authoring gate. The present catalog's security properties and freeze are unaffected.

## AE-003 — Workflow fault-envelope view

**Opportunity:** L3 assessors must join all material predicates under compatible fault assumptions. Seventeen individually convincing challenges could conceal incompatible surviving bases. A named-scenario matrix would make this easier to review.

**Exact evidence:** [threat model](../../../framework/threat-model.md), “Required threat record,” says **state supported combinations**; [assurance](../../../framework/assurance-levels.md) compares the same scoped property; ASSURE-P1/P2 join material dependencies and invalidators. [Common causes](../../../composition/COMMON-CAUSE-FAILURES.md), CC01–CC17, and the [L3 profile](../../../profiles/high-security-product-l3.md) expressly distinguish per-control challenges from simultaneous failure. The draft assessment has global scope plus per-control challenges, without an explicit scenario key relating every prerequisite to each challenge.

**Cases:** positive—compromise a broker while independent receiver and ledger remain protected for every dependent effect; adverse—the broker administrator also controls the required receiver, so a “surviving” claim fails; boundary—survive fault A or B separately while explicitly excluding A+B. The latter must remain expressible without inflating L3 into universal compound-fault tolerance.

**Strongest existing answer:** the architecture already requires coherent supported combinations; AE-001's record contradiction is expressible and prohibited. A workflow fault-envelope concept does not supply a new substantive boundary. No compliant unsafe trace has been demonstrated.

**Smallest improvement and alternative:** first design an assessment/profile matrix of scenario, transition, applicable predicates, compromised functions/common roots, actual surviving enforcers/observers and permitted residual operation. A normative architecture extension would be broader and more costly; defer it unless this representation cannot faithfully express a required combination using existing concepts. Keeping current plus manual matrix review preserves the requirement.

**Benefit/cost:** makes cross-control L3 reasoning inspectable; possible assessment-format migration and example regeneration. Catalog requirements, index joins, profile targets and source mappings can remain unchanged. Never infer survival from distinct labels. This improves a later assessment release, not a prerequisite for an architecture successor. Falsifier: a supported compound scope that the existing model cannot express or determinately reject would reopen architecture design.

## AE-004 — Typed joins and bootstrap expressiveness

**Opportunity:** native predicate/evidence arrays and stable, typed conditional-join identities could reduce parsing and duplication for tool authors.

**Evidence and prior disposition:** both [Golden](../../../controls/GOLDEN-CONTROL-SCHEMA-REVIEW.md) and [catalog schema reviews](../../../controls/CONTROL-CATALOG-SCHEMA-REVIEW.md) suggest this. Wave 3 already adds typed deployment `predicate_refs`/`requirement_ref`, exact validation of all 135 source/target/kind/condition tuples, and generated examples. The current [index](../../../controls/catalog-index.yaml) uses explicit kind plus prose `when`; [validator](../../../assessment/validate_instance.py), lines 390–432, checks activation decisions and supported nonactivation evidence. This is not an absent dependency model.

**Concrete cost:** a condition's prose is part of its identity, so even a wording correction needs deliberate migration; long instances repeat it. AE-002 proves a parser edge case, but not that native types require an architecture change. Human applicability still cannot be derived reliably from syntax alone.

**Bootstrap challenge:** CONFIG/ACCEPT/IDENTITY/EVID dependencies form staged cycles. [Threat-model staging](../../../framework/threat-model.md) and [composition trust boundaries](../../../composition/trust-boundaries.md), “Operational state machine,” already allow separately authorized, constrained inspection followed by protected observation/acceptance and bound activation. An installer using release credentials before acceptance violates EXEC-P2/AUTH/ACCEPT; it does not prove a circular architecture. If safe staging is unavailable, withhold activation.

**Smallest response:** retain normative bytes; design optional stable adjunct join IDs and generated decision-entry views preserving exact condition text/kind and revision. A worked bootstrap trace is a cheaper starting point. Consider a versioned schema migration only with a real consumer/interoperability requirement and equivalence tests. Do not turn prose `when` into an automated Boolean policy without semantics and absence-proof rules.

**Benefit/cost/uncertainty:** better references and editing; migration touches schema, validators, index consumers, generators, assessment examples and source backlinks. One-to-one IDs alone do not alter applicability; changing prerequisite/supporting kinds or conditions does. Defer format migration. Release can safely retain current identifiers with manual semantic assessment and the AE-002 correction separately designed.

## AE-005 — Authoring and reading burden

**Problem:** assessors must track repeated scope, version, ownership and evidence fields without making contradictory copies. The [catalog review](../../../controls/CONTROL-CATALOG-SCHEMA-REVIEW.md) counts 3,566 YAML lines, 2,318 required-member occurrences and 37 predicates. The four current base instances contain 2,735 / 2,745 / 3,660 / 2,762 lines. These counts establish volume, not measured human error or security strength.

**Strongest existing answer:** the [human catalog](../../../controls/CONTROL-CATALOG.md), family pages, reverse index, [walkthrough](../../../docs/explanatory/WORKED-WALKTHROUGH.md), profile selector and `assessment/examples/build_examples.py` already separate reading and machine surfaces. The framework distinguishes requirement, enforcement and evidence; deleting “duplicate” bindings could silently weaken a handoff. Wave 3 human usability was a desk review, not a participant study.

**Smallest response:** design a deployment authoring view that reuses protected object IDs and generates consistent facts, with a compact per-transition review showing failed/unknown dependencies. Include a documented runtime/dependency installation recipe and test command set; no tracked CI/dependency lock exists now. Preserve raw exact bindings and explicit owner decisions. Keeping the raw format is viable for expert use but offers no empirical usability result.

**Benefit/cost/uncertainty:** less repeated entry and more reproducible checks; tooling and generated-view changes only. Actual error/time savings need a bounded pilot with assessors; no numeric benefit is claimed. No need to remove normative fields or collapse outcomes to a score. Develop the authoring/pilot decision package; defer any schema simplification until the pilot demonstrates a concrete failure. This is optional release improvement, independent of AE-001/002 corrections.

## AE-006 — Fencing does not settle unknown historical consumption

**Problem:** implementers reading only “uncertain effects retain reservations until fenced or reconciled” in [capability authority semantics](../../../framework/capability-levels.md) could treat a future fence as permission to refund an already committed but unobserved effect. DELEG-P3 and DELEG-E3 also have terse fence alternatives that need their surrounding conditions.

**Counterexample to the weak reading:** a six-unit operation commits against a ten-unit budget; the receipt is lost; a fence prevents future old-epoch work. Refunding six and accepting another six exceeds ten. A future fence did not undo the first commitment.

**Strongest existing answer:** DELEG-P2 requires settled plus outstanding use within bounds; DELEG failure/recovery retains historical charges and reconciles authoritative outcomes. EVID-P2 keeps unknown post-effect outcomes unresolved. The [final red team](../../notes/wave3/FINAL-COMPOSITION-RED-TEAM.md) explicitly rejects fence-as-proof-of-noncommit. The harmful interpretation cannot satisfy the joined requirements, so no frozen control defect is established.

**Smallest response:** design an explanatory settlement table: known commit → charge once; verified noncommit plus exclusion of late work → release unused capacity; unknown historical commit plus future fence → retain conservative charge/reservation; partial outcome → charge known use and retain an upper bound for the rest. A future governed wording clarification is possible, but this task edits no canonical clause.

**Benefit/cost/uncertainty:** reduces a concrete reading hazard; existing conforming implementations need no new protection. The full contract remains determinate. Keeping current is safe only when read with the aggregate and evidence obligations. No runtime refund implementation was tested. Positive/noncommit, adverse/commit-before-fence and boundary/unavailable-receiver cases are desk analyses; indefinite capacity hold can be a legitimate availability cost. Develop documentation first. A proven refund interpretation consistent with both DELEG-P2 and EVID-P2 would overturn this disposition.

## AE-007 — Separation of requirements and assessment facts already delivered

The earlier schema reviews proposed a separate assessment-instance format. Wave 3 supplies [assessment-schema.yaml](../../../assessment/assessment-schema.yaml), four synthetic instances, typed fact/evidence IDs, freshness, findings, exceptions, owner decisions and five scoped outcomes. Normative evidence records remain procedures, not observations. [Profile decisions](../../../profiles/PROFILE-SELECTION-GUIDE.md) record permitted scope and human loss choices; costs narrow actual reach rather than waive L1.

The current instance can represent unknown provider evidence, expired acceptance, omitted routes and explicit residuals. AE-001 is a missed consistency check on representable facts, not failure to separate the layers. **ALREADY_ADDRESSED** for this earlier recommendation. No new axis, schema fork or duplicated control catalog is justified. Remaining ergonomics belongs to AE-005, and any future unrepresentable necessary fact would reopen a scoped schema question.

## AE-008 — No demonstrated need for a new domain or axis

**Candidate tested:** add an orchestration/AI peer domain, transition axis, independent-assurance level or broader capability ladder to handle multi-agent composition and active assessment.

**Strongest current answer:** [domains](../../../framework/domains.md) assign D1 data/history, D2 grants/delegation, D4 configuration/execution, D5 recipient routes, D6 component/build identity, D7 predicates/acceptance and D8 evidence/response. D3 is reserved. Workflow ownership joins these duties without giving the coordinator authority over their substantive decisions. [Lifecycle](../../../framework/lifecycle.md) tags are recurring placement, not mutually exclusive control applicability. A0–A3 summarizes effective reach including helpers and delayed consumers; L1–L3 adds explicit protection/evidence strength for the same property.

**Challenges:** an apparent A1 repository edit automatically launching privileged CI is already effectively A2/A3; an agentic reviewer reading Restricted source is covered by D1/D4/D5/D7; an assessor signing its own fabricated summary fails predicate-specific independent evidence and acceptance; separate grants releasing previously observed private data remain subject to protected history and combination authority. AUTH/ACCEPT/CONFIG through-use binding catches a changed target or artifact. No new owner is missing in these cases.

**Mapping evidence:** [traditional](../../../docs/explanatory/SDLC-TO-SASDLC.md), [Anthropic](../../../docs/explanatory/ANTHROPIC-SDLC-TO-SASDLC.md) and [human/agent](../../../docs/explanatory/HUMAN-VS-AGENT-CONTROLS.md) maps place workflow practices without treating intent files, hook gates, reviewer names or model diversity as boundaries. Retirement fits Maintain; continuous enforcement crosses stages. These are scoped comparisons, not proof of all vendor implementations.

**Disposition:** REJECT the unsubstantiated taxonomy/axis expansion for this release. It duplicates concepts and creates migration without demonstrated benefit. Keep current; improve transition and fault-scenario views at the assessment layer. A credible relevant effect with no assignable owner or unrepresentable authority/assurance condition would reopen the decision. No such effect was shown.

## AE-009 — Evidence limits remain real

All twenty-five attacks are constructed end-to-end traces; six finite models test selected projections. Four profile instances are synthetic and their overall target-level claims remain partial. The [Wave 3 decision](../../notes/wave3/WAVE3-DECISION.md), [usability review](../../notes/wave3/HUMAN-USABILITY-REVIEW.md) and [assessor threat model](../../../assessment/ASSESSMENT-AGENT-THREAT-MODEL.md) expressly retain provider opacity, route completeness, observer independence, semantic adequacy and human authority as external facts or judgment.

**Opportunity:** a later deployment pilot should collect actual helper/relay/queue/state inventories, receiver denial and settlement evidence, revocation propagation and common-root challenges; a reader pilot should test decision accuracy with unknowns and wrong-scope evidence. These are bounded ways to reduce uncertainty, not a general standards survey.

**Strongest current answer:** the architecture permits restricted reach or withheld claims when necessary evidence is unavailable; it excludes universal semantic safety and all-trust-root compromise. A truthful UNKNOWN is not a missing domain. DEFER deployment-strength conclusions until those observations exist. No current architecture successor follows from this evidence limitation. A research release may state these limits; certification, product-level effectiveness or empirical usability claims cannot safely release on this evidence.
