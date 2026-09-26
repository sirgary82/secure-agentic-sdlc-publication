# Wave 1.5 resolves eight bounded questions

**Status:** proposed research plan; no work below has been executed. **Evidence cutoff:** 2026-09-26 UTC. **Decision:** Wave 1.5 is required before domain/control drafting. This plan accompanies [SYNTHESIS.md](SYNTHESIS.md), which retains the eight revised navigation domains and all foundational principles while proposing 16 candidate families.

**RECOMMENDATION:** run eight finite work packages, not an open-ended search for every possible risk. Q1–Q5 gate freezing the framework's domain/control drafts. Q6/Q7 gate only claims relying on their missing evidence. Q8 supplies non-gating evidence leads. A package can close by demonstrating a property, rejecting an implementation pattern, narrowing a claim, or explicitly disabling an unsupported capability. “More research needed” without a bounded decision is not closure. Failures must remain in the record.

**FACT about present evidence:** Wave 1 contains standards analysis, official product descriptions, attributed incident accounts, original demonstrations, and conceptual counterexamples. It performed no experiments. The [bounded source review](REVIEW.md) checked 14 risk-selected claim groups; it did not test controls or audit every source. Multiple reports citing the same source are not independent experiments. Existing source limits and contradictory positions remain in the six reports and [source register](../../sources.md).

## 1. Priorities, owners, and stopping rule

Owner names below refer to research responsibilities for a future assignment. They do not create tasks, delegate work, or authorize live-system experiments now. All proposed experimental work uses isolated disposable fixtures, synthetic credentials/data, and explicitly recorded versions; its scope should be approved as part of that future assignment.

| ID | Priority | Decision | Lead / supporting workstreams | Gate |
|---|---|---|---|---|
| Q1 | P0 | Effective capability, independent stop points, delegation, budgets and revocation | E + F; B/C support | Required before capability/delegation drafting |
| Q2 | P0 | Approval/artifact binding, verifier independence and bounded automation | D + E; B/F support | Required before acceptance/assurance drafting |
| Q3 | P0 | Real enforcement coverage, policy integrity, downstream consumers, caches and egress | B + C; D/E support | Required before technical domain drafting |
| Q4 | P1 | Calibrated L1/L2/L3 applicability and evidence thresholds | D + E; A/F challenge | Required before level allocation is frozen |
| Q5 | P1 | Unique taxonomy ownership and coherent cross-domain handoffs | A + F; all domain owners validate | Required before domain boundaries are frozen |
| Q6 | P1 | Minimal trustworthy evidence and bounded information-flow claims | B + E; D/F support | Conditional: stronger label/telemetry/semantic-review claims only |
| Q7 | P1 | Source versions, inaccessible bodies and normative mapping precision | A; B–F source owners | Conditional: exact claims/mappings relying on unresolved material |
| Q8 | P2 | Missing primary incident/research evidence in four specific areas | C; B/E/F support | Non-gating unless evidence contradicts a core accepted assumption |

**RECOMMENDATION — overall exit:** Q1–Q5 each produce an accepted decision record, completed fixture/assessment matrix, explicit negative results, and changes required to the proposed structure. Every critical unresolved path is either bounded by supported evidence or removed from the supported profile. Conditional claims from Q6/Q7 are proven, narrowed, or withheld. Q8 is closed as a bounded source search even if no suitable evidence is found. A final integration decision may then authorize Wave 2; this plan does not itself do so.

## 2. Q1 — What authority survives delegation, cancellation, and an independent gate?

**OPEN QUESTION / unresolved decision:** define when effective-capability propagation stops, what an agent task can reach under existing authority, and what attenuation, aggregate budgets, revocation and residual-effect claims can be portable. Distinguish new independent authorization from a preexisting deterministic permission that already makes an effect reachable.

**Current evidence and gap:** C's Git/CI examples show downstream authority through writes/state; F explains why unlimited causal reach would incorrectly classify ordinary A0 advice as A3. RFC 8693 distinguishes delegation from impersonation but does not guarantee transitive revocation; actor history is not a transitive authorization rule. No dedicated agent-to-agent incident or cross-provider cancellation measurement was established. [C-02/C-09](C-incidents-failures.md#4-threat-and-failure-patterns-14-case-records), [F §3.2](F-framework-red-team.md#32-break-a0a3-before-assigning-controls-to-it), [E-S10/F-S09 — RFC 8693](https://www.rfc-editor.org/rfc/rfc8693.html)

**Owner:** E for grant/lifetime semantics, F for adversarial classification; B provides documented platform paths and C checks incident analogy limits.

**Method and fixtures:** construct three bounded authority graphs: (1) A0 advice crossing a genuinely new human authorization; (2) A1 workflow/state writer feeding a privileged automated consumer; (3) a parent/child/queue chain using both shared and exchanged credentials. Reuse Q2's gate criteria. For each record reads, writes, execution, recipients, grants, delegates, persistent state, policy owner, and unknown edges. Exercise scope expansion, resource substitution, multi-hop delegation, parallel fan-out, retry/duplicate operations, token expiry, parent cancellation, and partitioned or delayed execution. Set fixture-specific time/resource bounds before testing; measure behavior at the actual resource and queue, not just process exit. Record already completed irreversible effects separately.

**Measurable closure:** all three graphs receive consistent justified A0–A3 summaries plus descriptors; every edge is classified as existing authority, independent new authority, prohibited, or explicitly unsupported. Each of the eight test classes has recorded result/evidence. No tested descendant can exceed its grant or reset the aggregate budget without an independently authorized expansion. For each cancellation route, report measured cessation and residual authority against its predeclared bound. A failed/unsupported route closes by restricting the supported profile or disabling that path, never by assuming token ancestry proves revocation.

**Gating:** required. The framework may proceed with explicit bounded patterns rather than universal distributed cancellation, but cannot freeze the capability model while its stop rule is ambiguous.

**Outputs:** proposed `research/notes/wave1-5/Q1-authority-and-termination.md`; a compact grant/task descriptor, three diagrams, test matrix, classified residuals, and proposed changes to capability, delegation, W1-C03/04/15.

**Sequence:** first wave alongside Q2/Q3; final stop criteria depend on Q2, and empirical routes reuse Q3 fixtures. Supplies Q4/Q5.

## 3. Q2 — What makes acceptance independent and bound to the actual effect?

**OPEN QUESTION / unresolved decision:** specify the minimum approval object, state-binding and freshness semantics; define independence of authority, evidence, test execution, policy and judgment; decide when narrowly bounded automation can satisfy independent acceptance instead of new human review of each change.

**Current evidence and gap:** D-C03 proposes independent qualified review; B documents a vendor's risk-tiered automation and limited illustrative hooks; E/F require dependency analysis. SLSA Source L4 binds final revision/context but explicitly permits organizational Trusted Robot exceptions. NASA defines independence dimensions, not a coding-agent diversity or reviewer-count threshold. No universal portable approval representation or empirically sufficient model-review threshold was demonstrated. [D §9](D-secure-sdlc-baseline.md#9-conflicts-uncertainties-and-coverage-limits), [B §2](B-frontier-practices.md#2-existing-concepts-and-frameworks-to-reuse), [A-S16/D-S05 — Source requirements](https://slsa.dev/spec/v1.2/source-requirements), [E-S13 — NASA §4.4.1](https://standards.nasa.gov/sites/default/files/standards/NASA/B/0/NASA-STD-87398RevB.pdf)

**Owner:** D for baseline change acceptance, E for high-consequence independence; B supplies concrete mechanisms, F challenges common control and deception.

**Method and fixtures:** compare two protected acceptance patterns: a human-reviewed artifact promotion and an independently administered deterministic gate for one narrowly specified routine action class. Add deliberately weak controls as negative fixtures: self-controlled reviewer, substring hook/nonempty approval variable, and check result without artifact binding. Represent requester/approver, mandate, subject digest or immutable revision, action, resolved recipient/target, material parameters, policy version, required evidence, expiry/reuse semantics, and dispatch receipt. Test mutation after approval, wrong target, expired/revoked/replayed approval, stale evidence, changed check/policy, self-approval, misleading summaries, skipped/forged checks, and a race between verification and effect. Introduce common inputs to expose creator-controlled review evidence. Do not infer quantitative semantic safety from a small seeded-defect exercise.

**Measurable closure:** publish one minimum binding model with justified optional fields; all listed mutation/replay/self-control cases are either denied before the effect or explicitly excluded through narrower scope. Each accepted pattern identifies who can change policy, evidence, and grants, and why the creator cannot control the whole acceptance path. Decide the bounded-automation exception criteria and exclusions in writing. If equivalence to meaningful independent acceptance cannot be demonstrated, retain human review as the supported default and withhold the automation claim. State whether each gate qualifies as Q1's independent stop point.

**Gating:** required for W1-C05/12/13 and assurance semantics. A universal empirical measure of human/model judgment is non-gating; unsupported semantic guarantees are excluded.

**Outputs:** proposed `Q2-approval-and-independence.md`; approval/binding schema proposal, authority/dependency diagrams, adversarial result matrix, and explicit disposition of D/B/F disagreement. No schema changes are applied during this planning step.

**Sequence:** start alongside Q1/Q3; finalize with Q3's real alternate-route results; supply Q4/Q5.

## 4. Q3 — Do documented boundaries cover the actual execution path?

**OPEN QUESTION / unresolved decision:** identify the minimum evidence for external policy, containment and egress claims, including mutability of the enforcement chain, downstream consumers, setup, persistent state, and service-level recipients. Decide which deployment patterns the framework can defensibly describe as boundaries.

**Current evidence and gap:** B finds documented tool/firewall exclusions, client-version requirements, and policy-loading ambiguity. C has historical policy-root, Git-helper, cache, DNS, and permitted-service failures. Documentation is not a test of today's configured implementation; none of the reports performed runtime tests. [B §2/§9](B-frontier-practices.md), [C-01–C-11](C-incidents-failures.md), [B-S13 — GitHub exclusions](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-the-firewall), [B-S15 — Gemini policy](https://geminicli.com/docs/reference/policy-engine/)

**Owner:** B for representative architecture/version selection and documented claims, C for harmless failure fixtures, D/E for baseline/high-assurance assessment.

**Method and fixtures:** test two materially different architecture patterns: local workspace/IDE execution and hosted CI or remote-tool execution. Select pinned versions and a declared trusted base; selection should expose relevant joins, not rank vendors. Build a route matrix for eight classes: shell/subprocess, startup/setup, MCP/remote tool, browser/connector, host Git/helper consumer, CI/queue/delegate, shared cache/memory, and evidence/artifact output. Mark a class absent only with evidence. Submit malicious-intent calls directly without waiting for a model to follow injection. Use synthetic canaries and disposable state. Test:

- policy loading, config precedence, unavailable/corrupt policy, stale client, agent-writable script/interpreter/dependency, environment override and fallback;
- root/path/symlink indirection, hooks/helpers, mounts/sockets, neighboring jobs and post-session consumers;
- low-trust cache poisoning, cache miss/eviction, concurrent reuse and restored images;
- DNS/direct IP/IPv6/redirect/metadata routes, approved-host wrong tenant/account/resource, remote relays, logs and artifacts;
- denied action with real effect observation, required-boundary outage, and a permitted control action that proves the fixture is functional.

**Measurable closure:** both architectures have a completed route/owner/policy/version matrix with zero unclassified observed routes. Every relied-on boundary has a successful permitted case, a direct adversarial denied case, a policy-tamper case and a relevant outage case, with independent effect evidence. Every canary reaching an unauthorized sink or protected consumer is a recorded failure that changes the proposed claim/profile. Unsupported routes are removed, bounded by another tested mechanism, or explicitly withheld from conformance. Product documentation alone cannot close a runtime claim.

**Gating:** required for technical domain drafting, but success by every selected product is not required. Failed implementations can still establish an assessable vendor-neutral property and a disallowed pattern.

**Outputs:** proposed `Q3-enforcement-paths.md`; pinned environment manifest, route matrix, replayable harmless fixtures, results, failure explanations, and proposed evidence requirements for W1-C01/03/07/08/09/10/13.

**Sequence:** start early alongside Q1/Q2; share observed routes with both. Supplies Q4 and Q5; Q6 reuses event paths.

## 5. Q4 — Which properties and evidence belong at L1, L2, and L3?

**OPEN QUESTION / unresolved decision:** calibrate demanding but coherent assurance profiles without confusing implementation features, containment strength and evidence strength. Set the release-provenance minimum, independent-acceptance rules, boundary failure behavior, and criteria for high-assurance strengthening across artifact types.

**Current evidence and gap:** D requires authenticated platform release provenance at L1; E originally places it at L2. B/F require fail-closed relied-on L1 boundaries; E-C08 places explicit fail-closed authorization/isolation at L2. Synthesis provisionally chooses the stronger L1 property while retaining safe-operation distinctions. Neither standards nor reports establish universal numeric revocation, retention, patch, code-coverage, or reviewer-diversity thresholds. SLSA levels are different claims. [D-C08](D-secure-sdlc-baseline.md), [E-C06/E-C08](E-high-assurance.md), [SYNTHESIS §3/§6](SYNTHESIS.md), [D-S03 — SLSA Build](https://slsa.dev/spec/v1.2/build-requirements)

**Owner:** D/E jointly propose; A checks source applicability and F challenges the weakest path and aggregate claim.

**Method and fixtures:** produce three worked claim profiles: sensitive A0 assistance with hosted context; A2 isolated execution with no production path; and A1/A3 production delivery through independently controlled acceptance. For the production profile, cover compiled/container output, interpreted package/source delivery, and configuration-only promotion. Apply all 16 candidate families, specifying property, predicate, containment claim, trusted base, evidence type/depth, failure behavior, and non-applicability evidence. Contrast L1, L2, L3 using Q1–Q3 results. For build integrity, distinguish identified inputs, constrained inputs, reproducibility, and independent reproduction; justify each stronger requirement by attacker capability. Evaluate authority-service and evidence-service outage, resource exhaustion, rollback and recovery without requiring indiscriminate service shutdown.

**Measurable closure:** the three profiles and three delivery forms have no unexplained optional/required conflict. Every applicable L1 prerequisite has a verifiable implementation/evidence path; every L2/L3 addition states the attacker capability or confidence gap it changes. The provenance disagreement is resolved with minimum authentic subject/source/invocation/process fields and a defined direct-transfer analogue, or a documented narrower claim. Missing mandatory evidence blocks the corresponding claim rather than being averaged away. Performance/revocation/recovery bounds are justified per profile and linked to Q1/Q3 measurements; unsupported universal numeric thresholds are absent.

**Gating:** required for freezing level allocations. Safety-critical, classified, hardware-root, side-channel and jurisdiction-specific profiles are out of this Wave 1.5 minimum; draft exclusions rather than launching broad accreditation research.

**Outputs:** proposed `Q4-assurance-profiles.md`; applicability matrix, source/proposal distinction, provenance minimum, stronger-level rationale, failure-state table and recommended schema fields.

**Sequence:** begin a provisional matrix early; finalize after Q1–Q3, with Q6 limitations. Supplies final Q5 ownership validation and integration decision.

## 6. Q5 — Does the revised taxonomy assign every decision to one owner?

**OPEN QUESTION / unresolved decision:** validate whether eight technical domains plus mandatory G are clearer than additional peer domains or fully distributed D3. Decide whether D2/D8 subdomain splits suffice and whether evidence/provenance, secrets/key, approval and delegation profiles prevent gaps without duplicate controls.

**Current evidence and gap:** A/B/D/E/F agree that governance and cross-domain evidence need explicit ownership; they differ on chapter structure. F's preferred structure is reasoned, not empirically validated. C expressly declines to settle domain count from its case sample. Synthesis supplies proposed ownership and dependencies, not proof of assessor usability. [A §7](A-existing-frameworks.md#7-implications-for-provisional-domains), [F §7](F-framework-red-team.md#7-domain-taxonomy-alternatives-and-boundary-ownership), [SYNTHESIS §4](SYNTHESIS.md)

**Owner:** A and F perform separate mappings before comparing results; all future domain-owner roles validate their assigned decisions. This is a conditional future exercise, not a new delegation in this turn.

**Method and fixtures:** independently map all 16 families and a fixed ten-case sample: C-01, C-02, C-06, C-08, C-09, C-11, C-13, F-X04, F-X08, F-X10. For each identify primary decision owner, technical implementers, evidence producer/consumer, prerequisites, failure/recovery owner and cross-domain handoff. Compare three structures on those same cases: revised eight + G, D2/D8 split as peers, and D3 responsibilities fully distributed. Track missing owners, duplicated normative requirements and ambiguous handoffs. Use Q1–Q4 results to test the taxonomy under an actual failure, not just nouns.

**Measurable closure:** all 16 families and ten cases have exactly one accountable decision owner per distinct property, named implementers, explicit evidence consumers and zero unresolved critical ownership gaps. Conflicting assignments are reconciled in a decision log, preserving initial independent views. Choose a structure using these results; domain count is allowed to change. If a family must split to remove an ownership conflict, justify the distinct threat/property rather than expanding for symmetry.

**Gating:** required for domain-boundary freeze. This is an ownership validation exercise, not an attempt to prove universal taxonomy completeness.

**Outputs:** proposed `Q5-taxonomy-validation.md`; initial mappings, comparison table, reconciled owner graph and final KEEP/MERGE/SPLIT/ADD/REMOVE changes from the Wave 1 proposal.

**Sequence:** initial mapping can start from the synthesis; final decision follows Q1–Q4. It is the last required structural gate before the integration decision.

## 7. Q6 — What evidence and information-flow claims can be supported without creating new exposure?

**OPEN QUESTION / unresolved decision:** define minimal decision/effect records, completeness and failure policy; determine whether any bounded label-propagation or semantic-review claim warrants stronger assurance credit. Avoid turning transcripts, experimental labels, or model-review diversity into untested boundaries.

**Current evidence and gap:** B's FIDES discussion is based on experimental documentation, not audited implementation/paper. E/F distinguish evidence integrity from completeness and independent authority from semantic judgment. Logs can themselves export sensitive data. General decision-aid research is not a coding-agent review benchmark. [B-C06/B §9](B-frontier-practices.md), [E-C09](E-high-assurance.md), [F-C05](F-framework-red-team.md), [B-S18 — FIDES](https://learn.microsoft.com/en-us/agent-framework/agents/security), [E-S15 — audit controls](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf)

**Owner:** B/E, with D for audit needs and F for privacy/common-failure critique.

**Method and fixtures:** reuse Q3 events to trace one permitted and one denied sensitive-read, tool action, delegated job and promotion. Test authenticated origin, deletion/forgery, collector interruption, flood, duplicate/out-of-order events and teardown. Introduce synthetic sensitive markers into source, tool results and summaries; check evidence sinks and retention. For label propagation, assess only a bounded pipeline of retrieval → summary → memory → child → tool sink, with an authenticated label source and explicit declassification. For semantic review, inspect at most two relevant primary evaluations; retain result applicability and shared-context limitations instead of deriving universal thresholds.

**Measurable closure:** publish a minimal event schema linking task/lineage, actor/grant, policy, subject, target, decision and actual receipt, with field-level necessity/access/retention rationale. Demonstrate either coverage reconciliation or an explicit gap for every fixture transition. Define the action-specific response to evidence loss. Label propagation earns boundary credit only for the tested transforms and routes with externally enforced decisions; otherwise keep it experimental and support segregation. No unsupported numerical independence claim survives integration.

**Gating:** conditional. Minimal protected evidence remains mandatory under Q4; advanced information-flow or quantitative semantic-review claims are withheld if unproven. Their absence need not block conventional domain drafting once Q1–Q5 are closed.

**Outputs:** proposed `Q6-evidence-and-context.md`; event model, privacy/exposure map, coverage/failure matrix, bounded label result, and permitted versus withheld assurance claims.

**Sequence:** follows Q3 fixture instrumentation; informs Q4/Q5. No broad new evaluation campaign is required to close this package.

## 8. Q7 — Which source and version gaps matter to normative wording?

**OPEN QUESTION / unresolved decision:** determine which exact source clauses can support future requirements, what historical snapshots are reproducible, and whether inaccessible/rolling material changes a proposed mapping. Separate source retrieval from implementation verification.

**Current evidence and gap:** important standards and official sources were inspected, but rolling pages were generally not archived/hashed. The complete NIST 800-53 5.2.0 dataset was not compared with the fixed Rev. 5 PDF. NSA developer and NSA/CISA CI reports remained inaccessible; their existence supplies no detailed requirements. MCP's dated directory was on a mutable branch. ACS's README caveats are not a code audit. B completed the available playbook article text, but uninspected linked PDFs/whitepapers add no evidence. [A limitations](A-existing-frameworks.md#coverage-and-limitations), [B coverage](B-frontier-practices.md#coverage-and-access-limitations), [E coverage](E-high-assurance.md#coverage-and-confidence-limits), [REVIEW.md](REVIEW.md)

**Owner:** A coordinates; each originating workstream confirms its important claims and locators.

**Method:** prioritize the exact clauses used in Q1–Q4, capped initially at 24 distinct primary documents/pages rather than all 115 repeated records. Record immutable version/commit or preserved permissible snapshot, access date, digest where feasible, locator and quote/paraphrase status. Compare relevant 800-53 5.2.0 controls to the inspected PDF. Make at most two additional official retrieval attempts per inaccessible document, including an official co-author mirror; do not infer inaccessible content. Resolve product-release/documentation mismatches through Q3 or narrow the claim. Preserve resolved RFC metadata, Nx package-specific timing, Cline attribution, and SLSA Trusted Robot exceptions.

**Measurable closure:** every exact normative-source claim selected for drafting has an inspected version/locator or is explicitly removed/rephrased as a framework recommendation. All 24 prioritized records have verification/snapshot status; inability to archive is disclosed rather than hidden. Relevant catalog differences are dispositioned. Inaccessible documents close as excluded leads after bounded retrieval attempts unless a unique critical claim depends on them; that claim then remains withheld. No draft/demonstration/README is represented as a final standard or runtime proof.

**Gating:** conditional on the claim. Missing source snapshots do not block all drafting if the proposed property has sufficient verified support and limitations are visible. Exact compliance mappings relying on inaccessible or uninspected clauses remain blocked.

**Outputs:** proposed `Q7-source-and-version-audit.md`; prioritized claim-to-version matrix, corrected/additive source records, retrieval log and withheld mappings. Preserve contradictory source statements.

**Sequence:** can start immediately and proceed alongside Q1–Q3; finish claims needed by Q4 and the final integration decision.

## 9. Q8 — What does primary evidence establish in the four uncovered areas?

**OPEN QUESTION / unresolved decision:** determine whether the missing incident/research areas reveal a distinct boundary or change an existing candidate. Do not require an incident for every defensible architecture property, and do not relabel adjacent cases to fill a gap.

**Current evidence and gap:** C did not verify dedicated agent-to-agent delegation incidents, AI evaluation-runner/judge compromise, cross-tenant agent memory/state compromise, or OAuth consent/token-audience abuse. mcp-remote is command injection through authentication metadata, not proof of OAuth cryptographic failure. CI/worker escalation is not by itself a demonstrated agent-to-agent attack. F-X examples are constructed. [C coverage table](C-incidents-failures.md#coverage-and-open-questions), [C-S11 — original advisory](https://research.jfrog.com/vulnerabilities/mcp-remote-command-injection-rce-jfsa-2025-001290844/)

**Owner:** C, with B/E/F to judge architectural relevance.

**Method:** a bounded primary-source search for at most two useful cases per area, eight records maximum. For each area, make at most two search passes of four queries and inspect at most six plausible primary leads; record no suitable evidence if those bounds are exhausted. Prefer original researcher methods, maintainer advisories or incident postmortems. For each record distinguish incident, authorized experiment, benchmark, or conceptual analysis; preserve dates/versions, attacker powers, observed effect, and independent corroboration limits. Derive failure → violated assumption → boundary → property → candidate → verification. Evaluation cases must distinguish compromised runner/evidence/acceptance authority from a model simply giving a wrong score. Memory cases must identify tenant/session boundaries and data provenance. OAuth cases must identify issuer/audience/consent/resource semantics rather than treating all authentication-adjacent bugs alike.

**Measurable closure:** each of the four areas has a verified case record or an explicit “no suitable primary evidence found in this bounded search” record with queries/leads and exclusions. Every accepted case maps to an existing family or justifies a genuinely new distinct property; no unsupported prevalence, affected-population or current-product claim is introduced. Stop at eight accepted cases or completion of all four bounded searches, whichever occurs first.

**Gating:** non-gating. A newly verified counterexample that invalidates an accepted Q1–Q4 assumption reopens only the affected decision. Absence of public incidents does not establish absence of risk and does not require indefinite searching.

**Outputs:** proposed `Q8-evidence-gaps.md`; up to eight case/source records, exclusions/no-findings record, and explicit impact/no-impact decisions for the candidate inventory.

**Sequence:** can run independently during Wave 1.5; review any material finding before final integration. Do not delay domain drafting merely to complete a larger incident catalog.

## 10. Sequencing and final integration

**RECOMMENDATION:** begin Q1/Q2/Q3 and the bounded Q7/Q8 source work. Reuse the same fixture/event vocabulary rather than creating parallel incompatible schemas. Q6 uses Q3's instrumented paths. Q4 finalizes profiles after the authority, approval and execution results; Q5 then validates ownership against those decisions. This is a proposed sequence, not evidence of work already completed.

```mermaid
flowchart LR
    Q1["Q1 authority and termination"] --> Q4["Q4 assurance calibration"]
    Q2["Q2 acceptance and independence"] --> Q4
    Q3["Q3 real enforcement paths"] --> Q4
    Q3 --> Q6["Q6 evidence and context claims"]
    Q6 --> Q4
    Q7["Q7 source/version audit"] --> Q4
    Q4 --> Q5["Q5 final ownership validation"]
    Q5 --> DECIDE["Integration decision"]
    Q8["Q8 bounded evidence leads"] -.->|"only material contradictions"| DECIDE
    DECIDE -->|"accepted gates and scoped exclusions"| W2["Conditional Wave 2 drafting"]
```

The final integration output should be one decision record showing each gate's status, evidence location, rejected/narrowed claims, remaining non-gating gaps, proposed edits to axes/taxonomy/schema, and the conditional domain assignments from [SYNTHESIS §9](SYNTHESIS.md). It should also preserve the distinction between source-supported facts, engineering inferences, framework recommendations, and open questions.

**Stop here:** this document completes Wave 1's open-question deliverable. It neither runs Wave 1.5 fixtures nor starts domain/control chapters. The immediate next step is the bounded research program above, not expansion of the control catalog.
