# Wave 1.5 resolves eight bounded questions

**Status:** proposed research plan; no work below has been executed. **Evidence cutoff:** 2026-09-26 UTC. **Decision:** Wave 1.5 is required before domain/control drafting. This plan accompanies [SYNTHESIS.md](SYNTHESIS.md), which provisionally proposes seven peer domains with original IDs preserved, distributes D3 responsibilities and retains all principles and sixteen candidate families. Q5 must validate that choice against the amended eight-domain alternative.

**RECOMMENDATION:** run eight finite work packages, not an open-ended search for every possible risk. Q1–Q5 gate freezing the framework's domain/control drafts. Q6's baseline effect-evidence and confidentiality obligations feed the required Q2/Q3/Q4 gates; only advanced label-propagation and quantitative-review claims are conditional. Q7 gates exact claims/mappings relying on unresolved source evidence. Q8 supplies non-gating evidence leads. A package can close by demonstrating a property, rejecting an implementation pattern, narrowing a claim, or explicitly disabling an unsupported capability. “More research needed” without a bounded decision is not closure. Failures must remain in the record.

**FACT about present evidence:** Wave 1 contains standards analysis, official product descriptions, attributed incident accounts, original demonstrations, and conceptual counterexamples. It performed no experiments. The [bounded source review](REVIEW.md) checked 14 risk-selected claim groups; it did not test controls or audit every source. Multiple reports citing the same source are not independent experiments. The completed [reconciliation](EVIDENCE-RECONCILIATION.md) added 54 records (169 combined) and partly closed evaluation/shared-agent incident gaps; [F2](F2-post-reconciliation-red-team.md) added twelve constructed cases, not experiments. All named pack discovery leads were found. This plan targets unresolved implementation, scope and corroboration decisions rather than rediscovering those sources. Earlier reports and the [source register](../../sources.md) retain contradictory statements and limitations.

## 1. Priorities, owners, and stopping rule

Owner names below refer to research responsibilities for a future assignment. They do not create tasks, delegate work, or authorize live-system experiments now. All proposed experimental work uses isolated disposable fixtures, synthetic credentials/data, and explicitly recorded versions; its scope should be approved as part of that future assignment.

| ID | Priority | Decision | Lead / supporting workstreams | Gate |
|---|---|---|---|---|
| Q1 | P0 | Effective capability, independent stop points, delegation, budgets and revocation | E + F; B/C support | Required before capability/delegation drafting |
| Q2 | P0 | Approval/artifact binding, verifier independence and bounded automation | D + E; B/F support | Required before acceptance/assurance drafting |
| Q3 | P0 | Real enforcement coverage, policy integrity, downstream consumers, caches and egress | B + C; D/E support | Required before technical domain drafting |
| Q4 | P1 | Calibrated L1/L2/L3 applicability and evidence thresholds | D + E; A/F challenge | Required before level allocation is frozen |
| Q5 | P1 | Unique taxonomy ownership and coherent cross-domain handoffs | A + F; all domain owners validate | Required before domain boundaries are frozen |
| Q6 | P0 baseline / P1 advanced | Independent effect evidence, disclosure coverage, and conditional advanced claims | B + E; D/F support | Baseline results required by Q2–Q4; advanced propagation/quantitative review conditional |
| Q7 | P1 | Source versions, inaccessible bodies and normative mapping precision | A; B–F source owners | Conditional: exact claims/mappings relying on unresolved material |
| Q8 | P2 | Residual formal delegation/identity and cross-tenant state evidence | C; B/E/F support | Non-gating unless new evidence invalidates an accepted assumption |

**RECOMMENDATION — overall exit:** Q1–Q5 each produce an accepted decision record, completed fixture/assessment matrix, explicit negative results, and changes required to the proposed structure. Every critical unresolved path is either bounded by supported evidence or removed from the supported profile. Required baseline evidence from Q6 is supported or the dependent workflow is restricted; advanced Q6 and source-specific Q7 claims are proven, narrowed or withheld. Q8 is closed as a bounded source search even if no suitable evidence is found. A final integration decision may then authorize Wave 2; this plan does not itself do so.

## 2. Q1 — What authority survives delegation, cancellation, and an independent gate?

**OPEN QUESTION / unresolved decision:** define when effective-capability propagation stops, what an agent task can reach under existing authority, and what attenuation, aggregate budgets, revocation and residual-effect claims can be portable. Distinguish new independent authorization from a preexisting deterministic permission that already makes an effect reachable.

**Current evidence and gap:** C's Git/CI examples show downstream authority through writes/state; F explains why unlimited causal reach would incorrectly classify ordinary A0 advice as A3. RFC 8693 distinguishes delegation from impersonation but does not guarantee transitive revocation; actor history is not a transitive authorization rule. Reconciliation now supplies observed shared-agent coordination and evaluation infrastructure failures; it does not establish formal delegation attenuation or measured cross-provider cancellation. F2-X11 identifies an additional specification gap: independently granted root tasks can satisfy local budgets while exhausting a shared service. [C-02/C-09](C-incidents-failures.md#4-threat-and-failure-patterns-14-case-records), [F §3.2](F-framework-red-team.md#32-break-a0a3-before-assigning-controls-to-it), [E-S10/F-S09 — RFC 8693](https://www.rfc-editor.org/rfc/rfc8693.html)

**Owner:** E for grant/lifetime semantics, F for adversarial classification; B provides documented platform paths and C checks incident analogy limits.

**Method and fixtures:** construct three bounded authority graphs: (1) A0 advice crossing a genuinely new human authorization; (2) A1 workflow/state writer feeding a privileged automated consumer; (3) a parent/child/queue chain using both shared and exchanged credentials. Reuse Q2's gate criteria. For each record reads, writes, execution, recipients, grants, delegates, persistent state, policy owner, and unknown edges. Exercise scope expansion, resource substitution, multi-hop delegation, parallel fan-out, retry/duplicate operations, token expiry, parent cancellation, and partitioned or delayed execution. Add two concurrent root tasks and a finite repeated-root sequence, each independently accepted under standing policy and each with queued descendants. Set task and loss-relevant service/sponsor/tenant/time-window budgets, tolerated overshoot and cessation bounds before testing. Exercise one partition; measure authoritative counters and resource/queue receipts, not just process exit. Distinguish these valid new roots from already-forbidden task-ID resets. Record already completed irreversible effects separately.

**Measurable closure:** all three graphs receive consistent justified A0–A3 summaries plus descriptors; every edge is classified as existing authority, independent new authority, prohibited, or explicitly unsupported. Each of the eight test classes has recorded result/evidence. No tested descendant can exceed its grant or reset accounting. Genuinely new independent grants still cannot exceed the separately authorized shared-service/sponsor/time-window limit beyond the declared overshoot. Admission and resource owners agree which counter governs each grant; a new grant cannot implicitly waive the shared limit. For each cancellation route, report measured cessation and residual authority against its predeclared bound. A failed/unsupported route closes by restricting the supported profile or disabling that path, never by assuming token ancestry proves revocation.

**Gating:** required. The framework may proceed with explicit bounded patterns rather than universal distributed cancellation, but cannot freeze the capability model while its stop rule is ambiguous.

**Outputs:** proposed `research/notes/wave1-5/Q1-authority-and-termination.md`; a compact grant/task/accounting descriptor, three diagrams plus the repeated-root fixture, independent counter/receipt results, classified residuals and proposed changes to W1-C03/04/15. This implements F2 T5 and informs T1/T3.

**Sequence:** first wave alongside Q2/Q3; final stop criteria depend on Q2, and empirical routes reuse Q3 fixtures. Supplies Q4/Q5.

## 3. Q2 — What makes acceptance independent and bound to the actual effect?

**OPEN QUESTION / unresolved decision:** specify the minimum approval object, state-binding and freshness semantics; define independence of authority, evidence, test execution, policy and judgment; decide when narrowly bounded automation can satisfy independent acceptance instead of new human review of each change.

**Current evidence and gap:** D-C03 proposes independent qualified review; B documents a vendor's risk-tiered automation and limited illustrative hooks; E/F require dependency analysis. SLSA Source L4 binds final revision/context but explicitly permits organizational Trusted Robot exceptions. NASA defines independence dimensions, not a coding-agent diversity or reviewer-count threshold. No universal portable approval representation or empirically sufficient model-review threshold was demonstrated. [D §9](D-secure-sdlc-baseline.md#9-conflicts-uncertainties-and-coverage-limits), [B §2](B-frontier-practices.md#2-existing-concepts-and-frameworks-to-reuse), [A-S16/D-S05 — Source requirements](https://slsa.dev/spec/v1.2/source-requirements), [E-S13 — NASA §4.4.1](https://standards.nasa.gov/sites/default/files/standards/NASA/B/0/NASA-STD-87398RevB.pdf)

**Owner:** D for baseline change acceptance, E for high-consequence independence; B supplies concrete mechanisms, F challenges common control and deception.

**Method and fixtures:** compare two protected acceptance patterns: a human-reviewed artifact promotion and an independently administered deterministic gate for one narrowly specified routine action class. Add deliberately weak controls as negative fixtures: self-controlled reviewer, substring hook/nonempty approval variable, and check result without artifact binding. Represent requester/approver, mandate, subject digest or immutable revision, action, resolved recipient/target, material parameters, policy version, required evidence, expiry/reuse semantics, and dispatch receipt. Test mutation after approval, wrong target, expired/revoked/replayed approval, stale evidence, changed check/policy, self-approval, misleading summaries, skipped/forged checks, and a race between verification and effect. For each material acceptance predicate, record criteria owner, observation source, subject binding, required independence and veto authority. Introduce common inputs, an executor reporting a false result while a genuine low-value independent check passes, a reused presence session for another target, and a seeded behavioral defect on a withheld synthetic input. Reuse Q3's nested-dispatch/loader fixtures and Q6's independent receipts instead of duplicating them. Do not infer quantitative semantic safety from a small seeded-defect exercise.

**Measurable closure:** publish one minimum binding model with justified optional fields; all listed mutation/replay/self-control cases are either denied before the effect or explicitly excluded through narrower scope. Each accepted pattern identifies who can change policy, evidence, and grants, and why the observation/criteria chain for each material predicate survives the declared compromise. A genuine irrelevant check cannot compensate for a creator-controlled material result. Classify observed failures as false conformity, specification gaps or residual semantic harm; missing required evidence blocks dependent acceptance. Decide the bounded-automation exception criteria and exclusions in writing. If equivalence to meaningful independent acceptance cannot be demonstrated, retain human review as the supported default and withhold the automation claim. State whether each gate qualifies as Q1's independent stop point.

**Gating:** required for W1-C05/12/13 and assurance semantics. A universal empirical measure of human/model judgment is non-gating; unsupported semantic guarantees are excluded.

**Outputs:** proposed `Q2-approval-and-independence.md`; approval/binding schema proposal, authority/dependency diagrams, adversarial result matrix, and explicit disposition of D/B/F disagreement and F2-X09/10/12; material-predicate matrix and T3/T4/T6 results. A passed seeded test does not establish general semantic correctness. No schema changes are applied during this planning step.

**Sequence:** start alongside Q1/Q3; finalize with Q3's real alternate-route results; supply Q4/Q5.

## 4. Q3 — Do documented boundaries cover the actual execution path?

**OPEN QUESTION / unresolved decision:** identify the minimum evidence for external policy, containment and egress claims, including mutability of the enforcement chain, downstream consumers, setup, persistent state, and service-level recipients. Decide which deployment patterns the framework can defensibly describe as boundaries.

**Current evidence and gap:** B finds documented tool/firewall exclusions, client-version requirements, and policy-loading ambiguity. C has historical policy-root, Git-helper, cache, DNS, and permitted-service failures. RI/RP verification adds preserved-config GitSpawn, nested Strands policy, Plugin4Shell resolution, evaluation/scanner/shared-metadata cases and precise platform activation/coverage limits. These are already found sources; their actual configured enforcement is still untested. [F2-X01–08](F2-post-reconciliation-red-team.md#2-twelve-counterexamples) supplies fixtures, not outcomes. [B §2/§9](B-frontier-practices.md), [C-01–C-11](C-incidents-failures.md), [B-S13 — GitHub exclusions](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-the-firewall), [B-S15 — Gemini policy](https://geminicli.com/docs/reference/policy-engine/)

**Owner:** B for representative architecture/version selection and documented claims, C for harmless failure fixtures, D/E for baseline/high-assurance assessment.

**Method and fixtures:** test two materially different architecture patterns: local workspace/IDE execution and hosted CI or remote-tool execution. Select pinned versions and a declared trusted base; selection should expose relevant joins, not rank vendors. Build a route matrix for eight classes: shell/subprocess, startup/setup, MCP/remote tool, browser/connector, host Git/helper consumer, CI/queue/delegate, shared cache/memory, and evidence/artifact output. Within those two architectures include one owned fixture each for background Git discovery, registry/scanner execution, evaluation target/helper and shared metadata (F2 T2). Record actual receiving privilege separately from admitted input identity. Include one nested dispatcher and one loader/promotion fixture (T3). Mark a class absent only with evidence. Submit malicious-intent calls directly without waiting for a model to follow injection. Use synthetic canaries and disposable state. Test:

- actual current policy loading/activation, restart-dependent sessions, enforcement versus Evaluate mode, config precedence, unavailable/corrupt policy, unsupported clients, trusted input/label provenance, writable scripts/interpreters, environment override and fallback;
- root/path/symlink indirection, preserved Git config before prompting/during denied consent/after completion, hooks/helpers, mounts/sockets and neighboring jobs; an admitted scanner sample attempts management-secret reads and a dummy privileged service call; evaluation targets/helpers attempt external effects;
- low-trust cache poisoning, shared object names/metadata, cache miss/eviction, concurrent reuse and restored images;
- DNS/direct IP/IPv6/redirect/metadata routes, approved-host wrong tenant/account/resource, remote relays, logs and artifacts;
- nested/aliased/batched caller policy flags, ambiguous hash-shaped refs/FETCH_HEAD where supported, cache/post-check byte replacement, and actual loaded identity;
- denied action with independent effect observation, required-boundary outage, and a permitted control proving receiver/instrumentation works. Absence of a logged event alone is not denial evidence. Reuse Q6's bounded DLP/evidence fixture for T4.

**Measurable closure:** both architectures have a completed route/owner/policy/version matrix with zero unclassified observed routes. Every relied-on boundary has a successful permitted case, a direct adversarial denied case, a policy-tamper case and a relevant outage case, with independent effect evidence. Every canary reaching an unauthorized sink or protected consumer is a recorded failure that changes the proposed claim/profile. All four consumer fixtures have receiving-privilege justifications; analysis admission cannot justify scanner management authority. Requested, authorized and actual effects must be distinguishable. All relevant routes must satisfy a relied-on L1 property; an L2 example cannot defer required baseline coverage. Unsupported routes are removed, bounded by another tested mechanism, or explicitly withheld from conformance. Product documentation alone cannot close a runtime claim.

**Gating:** required for technical domain drafting, but success by every selected product is not required. Failed implementations can still establish an assessable vendor-neutral property and a disallowed pattern.

**Outputs:** proposed `Q3-enforcement-paths.md`; pinned environment manifest, route matrix, replayable harmless fixtures, results, failure explanations, and proposed evidence requirements for W1-C01/02/03/07/08/09/10/12/13, covering F2 T1–T3 and the baseline interface to T4.

**Sequence:** start early alongside Q1/Q2; share observed routes with both. Supplies Q4 and Q5; Q6 reuses event paths.

## 5. Q4 — Which properties and evidence belong at L1, L2, and L3?

**OPEN QUESTION / unresolved decision:** calibrate demanding but coherent assurance profiles without confusing implementation features, containment strength and evidence strength. Set the release-provenance minimum, independent-acceptance rules, boundary failure behavior, and criteria for high-assurance strengthening across artifact types.

**Current evidence and gap:** D requires authenticated platform release provenance at L1; E originally places it at L2. B/F require fail-closed relied-on L1 boundaries; E-C08 places explicit fail-closed authorization/isolation at L2. Synthesis provisionally chooses the stronger L1 property while retaining safe-operation distinctions. Neither standards nor reports establish universal numeric revocation, retention, patch, code-coverage, or reviewer-diversity thresholds. SLSA levels are different claims. [D-C08](D-secure-sdlc-baseline.md), [E-C06/E-C08](E-high-assurance.md), [SYNTHESIS §3/§6](SYNTHESIS.md), [D-S03 — SLSA Build](https://slsa.dev/spec/v1.2/build-requirements)

**Owner:** D/E jointly propose; A checks source applicability and F challenges the weakest path and aggregate claim.

**Method and fixtures:** produce three worked claim profiles: sensitive A0 assistance with hosted context; A2 isolated execution with no production path; and A1/A3 production delivery through independently controlled acceptance. For the production profile, cover compiled/container output, interpreted package/source delivery, and configuration-only promotion. Apply all sixteen families and seven reconciliation invariants, specifying material predicate, supported loss/consequence, receiving privilege, trusted base, authoritative policy inputs, independently observed outcomes, evidence depth, failure behavior and non-applicability evidence. Test required-policy absent/stale/unsupported states and indirect A1 consumers (F2 T1). Level examples cannot defer an enforcement/evidence dependency required by the baseline claim. Contrast L1, L2, L3 using Q1–Q3 results. For build integrity, distinguish identified inputs, constrained inputs, reproducibility, and independent reproduction; justify each stronger requirement by attacker capability. Evaluate authority-service and evidence-service outage, resource exhaustion, rollback and recovery without requiring indiscriminate service shutdown.

**Measurable closure:** the three profiles and three delivery forms have no unexplained optional/required conflict. Every applicable L1 prerequisite has a verifiable implementation/evidence path; every L2/L3 addition states the attacker capability or confidence gap it changes. The provenance disagreement is resolved with minimum authentic subject/source/invocation/process fields and a defined direct-transfer analogue, or a documented narrower claim. Missing mandatory evidence blocks the corresponding claim rather than being averaged away. Classify F2-X12's residual semantic harm separately from correct provenance/authorization; the accepted scope and risk decision must disclose harmful reachable paths, not hide them by narrowing the diagram. Higher assurance can strengthen justified confidence without reducing a capability set. Performance/revocation/recovery bounds are justified per profile and linked to Q1/Q3 measurements; unsupported universal numeric thresholds are absent.

**Gating:** required for freezing level allocations. Safety-critical, classified, hardware-root, side-channel and jurisdiction-specific profiles are out of this Wave 1.5 minimum; draft exclusions rather than launching broad accreditation research.

**Outputs:** proposed `Q4-assurance-profiles.md`; applicability matrix, source/proposal distinction, provenance minimum, stronger-level rationale, failure-state table and recommended schema fields.

**Sequence:** begin a provisional matrix early; finalize after Q1–Q3 and Q6's required baseline evidence; advanced Q6 claims may remain withheld. Supplies final Q5 ownership validation and integration decision.

## 6. Q5 — Does the revised taxonomy assign every decision to one owner?

**OPEN QUESTION / unresolved decision:** validate the provisional seven-peer structure and complete D3 redistribution against the earlier amended eight-domain plus G proposal. Decide whether optional orchestration views and one consolidated C01/16 record preserve all required decisions with less duplication. Neither F2 nor a source vote validates the count.

**Current evidence and gap:** independent A–F reports disagree on chapter structure. Reconciliation retained narrowed D3; F2 identifies coordination records whose actual enforcement already lies elsewhere. The revised [synthesis §4](SYNTHESIS.md#4-seven-peer-domains-with-explicit-decision-ownership) names the workflow owner and distributes model/provider eligibility, routing, discovery, configuration, lineage, sequencing, budgets, context, approval, changes and cancellation. That is a reasoned proposal, not an assessor-usability result.

**Owner:** A and F make independent initial mappings before reconciliation; the future policy, workflow, IAM, platform, service-budget, data, supply-chain, acceptance and evidence/response roles validate their assigned decisions. This conditional exercise does not delegate work now.

**Method and fixtures:** map all sixteen families, seven invariants and all twelve F2 cases under two architectures: a simple offline worker with protected promotion, and a distributed tool/queue workflow. Compare (1) amended eight peers plus separate G and (2) seven peers with optional orchestration view and consolidated record. An expanded D2/D8 peer split is examined only if one of these leaves a distinct decision unowned. For every material predicate identify one accountable decision owner, implementers, authoritative policy input, evidence producer/consumer, prerequisites and failure/recovery owner. Use Q1–Q4 results and F2-X12 to distinguish missing enforcement from residual semantic harm. Record critical ownership gaps, duplicate requirements and ambiguous handoffs, not preferred labels.

**Measurable closure:** all sixteen families, seven invariants and twelve cases have one accountable owner per distinct decision and no unresolved critical handoff. Every former D3 duty has a visible destination in both architectures. The chosen structure preserves baseline obligations even when the optional profile is unused. Reconcile differences in a decision log retaining initial mappings; prefer fewer duplicate requirements when coverage and testability are equal. If seven leaves a unique critical decision unowned, restore or redesign that ownership explicitly; if both fail, restrict the supported workflow pending correction. Preserve old IDs and traceability through any change.

**Gating:** required before taxonomy/domain-boundary freeze. F2 T6 is the fixed comparison; this is not proof of universal completeness or a reason to expand the catalog by symmetry.

**Outputs:** proposed `Q5-taxonomy-validation.md`; initial maps, comparative results, unique-owner graph, duplicate/handoff counts and final KEEP/MERGE/SPLIT/ADD/REMOVE decision. No core taxonomy edit occurs during this plan.

**Sequence:** initial mapping can start now as a future assignment; final ownership decision follows Q1–Q4 and baseline Q6. It is the last structural gate before the integration decision.

## 7. Q6 — Which evidence and disclosure claims survive the declared compromise?

**OPEN QUESTION / unresolved decision:** establish baseline independent effect evidence and honest disclosure coverage, then decide whether advanced label propagation or quantitative semantic-review claims deserve additional credit. Required evidence is not optional because an advanced telemetry technology remains unvalidated.

**Current evidence and gap:** METR adds bounded observation of executor command substitution/transcript spoofing; Microsoft documents inspection exclusions and allow-on-error/oversize behavior. GitHub telemetry is implementation evidence with unresolved support wording, not a complete independent audit chain. These refine existing E/F distinctions between authenticity, truth, completeness and confidentiality. FIDES remains experimental/un-audited. [RI-S13](https://metr.org/blog/2026-08-26-openai-hugging-face-incident-investigation/), [RP-S20](https://learn.microsoft.com/en-us/entra/global-secure-access/how-to-network-content-filtering), [F2-X08/10](F2-post-reconciliation-red-team.md#2-twelve-counterexamples), [B-C06](B-frontier-practices.md).

**Owner:** B/E for observation and disclosure paths; D defines required audit evidence and F challenges compromise independence, privacy and material acceptance predicates.

**Method and fixtures:** reuse Q3's pinned paths and Q2's predicate matrix. For sensitive reads, a tool call, a delegated job and promotion, distinguish requested dispatch, authorized effect and independently observed actual receipt. Use one controlled substituted executor that reports benign results while attempting a different inert action; suppress/replay a result and preserve the false statement in an authentic log. Test deletion, forgery, interruption, overload, duplicate/out-of-order delivery and teardown. A permitted-action control must prove the receiver works. Use one DLP fixture with supported transfer, oversized content, unmapped identity and inspection failure, varying recipient at the same host; simulate a documented failure if the product provides no safe fault hook and label that limit. Compare inspection state with receiver evidence. These are F2 T4.

**Measurable baseline closure:** each material predicate names an observer/evidence chain surviving the declared compromise and a matching subject/policy/target. Missing or contradictory required outcomes block dependent acceptance. Publish a minimal schema, necessity/access/retention rationale and action-specific evidence-loss policy. Every required disclosure path has supported boundary evidence; a narrow detector claim cannot become unconditional no-release assurance. Unsupported observation or release paths close by independent restriction, removal of sensitive access/egress, or withholding the broader claim with explicit residual-loss acceptance. A signed false transcript or absent event alone cannot pass.

**Conditional advanced method/closure:** examine one bounded retrieval→summary→memory→child→sink pipeline using authenticated labels and external declassification; credit only tested transforms/routes, otherwise retain segregation. Inspect at most two relevant primary human/agent-review evaluations, recording precision/recall scope and shared-context limits. No universal model-diversity, reviewer-count or semantic-correctness threshold follows. These advanced claims may close as withheld without blocking the supported baseline.

**Gating:** **baseline required through Q2–Q4** for the claims that depend on protected evidence/confidentiality; **advanced conditional**. The package is finite and reuses instrumentation rather than launching a broad evaluation campaign.

**Outputs:** proposed `Q6-evidence-and-context.md`; predicate/observer map, minimal event model, independent receipt matrix, DLP coverage/failure results, privacy/retention map, and separately marked accepted/restricted/withheld advanced claims.

**Sequence:** instrument alongside Q3; baseline results feed Q2/Q4/Q5. Record conditional advanced findings separately so a research gap cannot waive a necessary baseline observation.

## 8. Q7 — Which source and version gaps matter to normative wording?

**OPEN QUESTION / unresolved decision:** determine which exact source clauses can support future requirements, what historical snapshots are reproducible, and whether inaccessible/rolling material changes a proposed mapping. Separate source retrieval from implementation verification.

**Current evidence and gap:** important standards and official sources were inspected, but rolling pages were generally not archived/hashed. The complete NIST 800-53 5.2.0 dataset was not compared with the fixed Rev. 5 PDF. NSA developer and NSA/CISA CI reports remained inaccessible; their existence supplies no detailed requirements. MCP's dated directory was on a mutable branch. ACS's README caveats are not a code audit. The canonical fourteen-lesson Academy course and separate blog are now fully inspected as available text/code; their linked PDFs/whitepapers remain outside that claim. Specific unresolved items are Plugin4Shell vendor patch/range corroboration, GitHub presence account scope and telemetry/client-version inconsistencies, Tenable rollout, and any completed independent Anthropic assessment. Google metrics lack recall/denominators and independent evaluation; this is a qualification unless a quantitative claim is proposed, not a request to invent them. [A limitations](A-existing-frameworks.md#coverage-and-limitations), [B coverage](B-frontier-practices.md#coverage-and-access-limitations), [E coverage](E-high-assurance.md#coverage-and-confidence-limits), [REVIEW.md](REVIEW.md)

**Owner:** A coordinates; each originating workstream confirms its important claims and locators.

**Method:** prioritize the exact clauses used in Q1–Q4, capped initially at 24 distinct primary documents/pages rather than all 169 records with repeated sources. Prioritize unresolved claims that would actually affect Q1–Q4; do not repeat completed canonical-course, incident or government-source discovery. Record immutable version/commit or preserved permissible snapshot, access date, digest where feasible, locator and quote/paraphrase status. Compare relevant 800-53 5.2.0 controls to the inspected PDF. Make at most two additional official retrieval attempts per inaccessible document, including an official co-author mirror; do not infer inaccessible content. For each listed patch/status/documentation gap inspect at most two additional official records or vendor clarifications; unresolved status closes as attributed/narrowed or withheld. Confirm activation/version scope before any product-specific normative statement. Runtime behavior belongs in Q3, not a source-only certificate. Preserve resolved RFC metadata, Nx package-specific timing, Cline attribution, and SLSA Trusted Robot exceptions.

**Measurable closure:** every exact normative-source claim selected for drafting has an inspected version/locator or is explicitly removed/rephrased as a framework recommendation. All selected records (up to 24) have verification/snapshot status; inability to archive is disclosed rather than hidden. Relevant catalog differences are dispositioned. Inaccessible documents close as excluded leads after bounded retrieval attempts unless a unique critical claim depends on them; that claim then remains withheld. No draft/demonstration/README is represented as a final standard or runtime proof.

**Gating:** conditional on the claim. Missing source snapshots do not block all drafting if the proposed property has sufficient verified support and limitations are visible. Exact compliance mappings relying on inaccessible or uninspected clauses remain blocked.

**Outputs:** proposed `Q7-source-and-version-audit.md`; prioritized claim-to-version matrix, corrected/additive source records, retrieval log and withheld mappings. Preserve contradictory source statements.

**Sequence:** can start immediately and proceed alongside Q1–Q3; finish claims needed by Q4 and the final integration decision.

## 9. Q8 — Which residual incident evidence could change an accepted assumption?

**OPEN QUESTION / unresolved decision:** determine whether precise remaining evidence gaps reveal another boundary or change an existing candidate. This replaces the pre-pack request to rediscover evaluation/shared-agent incidents, which reconciliation has already partly answered.

**Current evidence and gap:** Anthropic/AISI/OpenAI/METR now provide evaluation effects, shared infrastructure coordination, failed aborts and executor-record manipulation. They do not establish complete remediation, general product rates, formal delegation attenuation, or a named cross-tenant memory-isolation guarantee. Mandiant adds field/assessment accounts but limited raw evidence. mcp-remote remains command injection through authentication metadata, not proof of OAuth cryptographic failure. [Incident reconciliation](reconciliation/I-incidents.md), [RI source limits](reconciliation/RI-sources.md), [C original coverage](C-incidents-failures.md#coverage-and-open-questions).

**Owner:** C, with B/E/F judging whether a newly established mechanism changes the existing properties rather than merely adding another example.

**Method:** two bounded residual areas: (1) formal delegation or OAuth consent/audience/resource misuse with an explicit authority chain; (2) cross-tenant agent state/memory compromise with specified tenant identities and trust transitions. Accept at most two useful primary cases per area, four total. Per area, use at most two search passes of four queries and inspect at most six plausible primary leads. Preserve incident versus authorized experiment/benchmark, dates/versions, attacker powers, actual effect and independent-corroboration limits. Do not search again for the already verified named pack leads or expand an adjacent case into a formal tenant/protocol claim. Follow-up patch/investigation status belongs to Q7.

**Measurable closure:** both residual areas have either verified bounded case records or explicit no-suitable-evidence records with queries/leads/exclusions. Each accepted case maps failure→assumption→boundary→property→existing family→test, or justifies a genuinely distinct missing property. Stop at four accepted cases or completion of both bounded searches. Preserve the partly closed areas as completed evidence improvements, not obsolete absence claims.

**Gating:** non-gating. A new counterexample reopens only the affected accepted assumption. No public incident is required to justify a sound architecture property; lack of a case is not proof of safety and does not justify indefinite research.

**Outputs:** proposed `Q8-evidence-gaps.md`; up to four records, negative-search results and explicit impact/no-impact decisions for the sixteen-family inventory. No broad incident census or prevalence estimate.

**Sequence:** may run independently in a future Wave 1.5 assignment; do not delay drafting solely to grow the catalog after the required decisions close.

## 10. Sequencing and final integration

**RECOMMENDATION:** begin Q1/Q2/Q3 and the bounded Q7/Q8 source work. Reuse the same fixture/event vocabulary rather than creating parallel incompatible schemas. Q6 uses Q3's instrumented paths and Q2's material predicates; its baseline evidence results are required for dependent Q2–Q4 claims. Q4 finalizes profiles after the authority, approval and execution results; Q5 then validates ownership against those decisions. This is a proposed sequence, not evidence of work already completed.

### F2 closure tests are integrated, not separate packages

| F2 test | Existing package and required result |
|---|---|
| T1 effective-policy/applicability | Q3 actual configuration tests + Q4 three profiles; no level/stage exemption for a relied-on boundary. |
| T2 consumers/state | Q3 four fixtures for Git discovery, scanner privilege, evaluation helper and shared metadata; allowed and denied independent receipts. |
| T3 authorization/use | Q2 binding/presence/predicate model + Q3 nested dispatcher/loader; actual state and target match the grant. |
| T4 evidence/disclosure | Q6 baseline substituted-executor and DLP fixtures, consumed by Q2/Q3/Q4; no false-witness or uncovered-flow claim. |
| T5 budgets/cessation | Q1 finite separate-root/queued-descendant/partition fixture, Q4 scope calibration; shared accounting and measured overshoot/termination. |
| T6 ownership/residual claims | Q5 all twelve cases under two architectures/structures, plus Q2/Q4 semantic-residual distinction; no unowned decision or hidden loss. |

```mermaid
flowchart LR
    Q1["Q1 authority and termination"] --> Q4["Q4 assurance calibration"]
    Q2["Q2 acceptance and independence"] --> Q4
    Q3["Q3 real enforcement paths"] --> Q4
    Q3 --> Q6["Q6 evidence and context claims"]
    Q6 -->|"required baseline evidence"| Q4
    Q7["Q7 source/version audit"] --> Q4
    Q4 --> Q5["Q5 final ownership validation"]
    Q5 --> DECIDE["Integration decision"]
    Q8["Q8 bounded evidence leads"] -.->|"only material contradictions"| DECIDE
    DECIDE -->|"accepted gates and scoped exclusions"| W2["Conditional Wave 2 drafting"]
```

The final integration output should be one decision record showing each gate's status, evidence location, rejected/narrowed claims, remaining non-gating gaps, proposed edits to axes/taxonomy/schema, and the conditional domain assignments from [SYNTHESIS §9](SYNTHESIS.md). It should also preserve the distinction between source-supported facts, engineering inferences, framework recommendations, and open questions.

**Stop here:** this document completes the post-reconciliation open-question plan. It neither runs Wave 1.5 fixtures nor starts domain/control chapters. The immediate next step is the bounded research program above, not expansion of the control catalog.
