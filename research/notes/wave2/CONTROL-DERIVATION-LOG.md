# Control derivation and granularity decisions

**Authority:** Astra, Wave 2 lead. Architecture v0.1 remains frozen. Human approval of the golden milestone authorizes completion of this catalog, not a framework release or deployment certification.

## Method and provenance

Start from the [sixteen-family inventory](../../../controls/CONTROL-FAMILY-MAP.md), the [fifty original proposals](../wave1/SYNTHESIS.md#traceability-and-rejected-interpretations), the frozen architecture and eight human-approved golden records. Luna inventories and qualifies existing primary evidence. Sol derives candidate outcomes and proposes decomposition. Astra decides boundaries, reviews drafts and adversarial attempts, and accepts each final record. Schema validation is a separate mechanical gate.

The test for a new control is a distinct outcome, accountable decision, enforcer, evidence requirement, applicability or failure handling that needs independent assessment. Another threat, vendor mechanism, lifecycle tag or family heading is insufficient. The result has no predetermined control count.

## Property decisions

| Family / candidate | Decision | Result and boundary rationale |
|---|---|---|
| C01 effective scope/configuration and protected changes | KEEP | `SASDLC-CONFIG-001`: D4 applies protected owner-approved configuration at activation/change and demonstrates effective state. EXEC confines consumers; SUPPLY establishes material identity; neither alone protects configuration selection/fallback. |
| C02 authentic sponsor/workload/session identity | SPLIT | `SASDLC-IDENTITY-001`: protected issuer and receiver binding establish who is acting. AUTH separately determines the operations permitted to that actor. |
| C02 credential and signing/broker custody | SPLIT | `SASDLC-SECRET-001`: protects credentials and privileged use interfaces. An authentic principal can still extract a secret; issuer attribution does not establish safe custody. |
| C03 task/resource operation authorization | KEEP | Golden `SASDLC-AUTH-001`, unchanged. Direct, delegated, queued and alternate routes are tests of one current operation-authority property. |
| C04 delegation, aggregate effects and uncertain settlement | KEEP | Golden `SASDLC-DELEG-001`, unchanged. Attenuation and all applicable shared budgets jointly govern aggregate admission; policy-only quotas are not a substitute. |
| C05 authoritative source/policy acceptance | COMBINE | Golden `SASDLC-ACCEPT-001` covers distinct source/policy decisions; AUTH controls actual write authority, CONFIG applies accepted policy, BUILD preserves delivery lineage. A duplicate source-review record adds no independent outcome. C05 remains an explicit family and assessment view. |
| C06 classified observation/context/provider exposure | KEEP | `SASDLC-DATA-001`: D1 defines permitted observation and processing; storage/context enforcers restrict actual exposure. EGRESS separately binds outgoing release to recipient. |
| C06 untrusted context cannot grant authority | COMBINE | DATA preserves externally established origin/classification and bounds observation; CONFIG protects policy, AUTH grants effects, ACCEPT protects criteria and observations. Model instructions, labels, summaries and compaction cannot create authority. No extra prompt-compliance boundary is claimed. |
| C06 retention and disposal after observation | SPLIT | `SASDLC-RETAIN-001`: storage/provider lifetime, access and expiry remain after a read or task ends. Copy/restore/disposal evidence differs from observation admission. Opaque provider deletion cannot be invented. |
| C07 recipient-aware communication | KEEP | Golden `SASDLC-EGRESS-001`, unchanged. Service, DNS, metadata, log and relay paths are coverage obligations, not separate vendor controls. |
| C08 complete execution path containment | KEEP | Golden `SASDLC-EXEC-001`, unchanged. It explicitly covers bootstrap, helpers, tools, scanners, queues and later consumers. |
| C09 shared/persistent-state import | COMBINE | EXEC already constrains cross-trust consumers and imports; DATA covers ordinary context observation, RETAIN lifetime, SUPPLY executable identity and ACCEPT privileged promotion. A second cache-isolation record would repeat the same boundary. C09 documentation must test content, names/metadata, parallel users and restore. |
| C10 admission through loaded identity | KEEP | Golden `SASDLC-SUPPLY-001`, unchanged. A component-specific plugin/model/skill control would duplicate it. Admission does not grant execution privilege or prove semantic safety. |
| C10 newly adverse information about unchanged material | COMBINE | VULN handles discovery-to-disposition once, retaining D6's admission decision and D7 reacceptance. Identity can remain correct while suitability becomes invalid. |
| C11 actual source/input/process/output linkage | KEEP | `SASDLC-BUILD-001`: authentic derivation/transfer facts and consumer expectations. SUPPLY's admitted component identity does not establish that an output came from accepted source under the claimed process. Interpreted/configuration delivery needs authentic transfer linkage without fictional compilation. |
| C11 controlled inputs / stronger closure | COMBINE | BUILD must identify the inputs and parameters material to its declared derivation; SUPPLY/EXEC/EGRESS constrain acquisition and execution. Stronger input closure or reproduction is a justified profile requirement, not an unconditional new control or universal L1 mandate. |
| C12 independence of material acceptance | KEEP | Golden `SASDLC-ACCEPT-001`, unchanged. Each material predicate needs relevant protected criteria, authority and observations; counting reviewers is insufficient. |
| C12 adequacy of security verification | SPLIT | `SASDLC-VERIFY-001`: a protected threat/requirement/method/result map prevents empty or irrelevant predicates from passing independently. This is bounded security verification, not complete defect discovery. C16 separately judges the whole workflow argument. |
| C13 consequential-use binding | COMBINE | ACCEPT binds actual subject/artifact/operation/target/effect through use; AUTH supplies current authority; BUILD supplies release lineage. Keep C13 as an explicit view with substitution/stale-approval procedures rather than another approval checkbox. |
| C14 actual-effect evidence | KEEP | Golden `SASDLC-EVID-001`, unchanged. Protected storage does not establish a truthful observation; receipts cannot prevent a prior disclosure. |
| C15 effective withdrawal and trusted restoration | KEEP | Golden `SASDLC-REVOKE-001`, unchanged. Separate grant, credential, process, queue, lease, state and receiver outcomes remain explicit. |
| C15 weakness intake, affected scope and verified disposition | SPLIT | `SASDLC-VULN-001`: closes the gap between newly learned weakness and accountable remediation/mitigation/withdrawal. REVOKE starts from a withdrawal decision; it does not supply discovery or remediation adequacy. D8 coordinates; substantive owners retain their decisions. |
| C16 maintained scoped assurance and invalidation | KEEP | `SASDLC-ASSURE-001`: one joined argument connects actual scope, mandatory dependencies and current evidence. A case document is governance, not confinement. Material changes invalidate dependent reliance. |

No rejected working label was allocated a stable ID. The accepted golden IDs are preserved. No family or historical proposal disappears when several families share a property.

## Rejected interpretations

- **REJECT** model obedience, prompt delimiters or model-created trust labels as a hard boundary. They may support defense in depth; effects still need protected enforcers.
- **REJECT** one family, vendor feature, tool type or assurance level per control as a drafting rule.
- **REJECT** signatures, provenance, reproducibility, scanner silence or another reviewer as sufficient evidence of benign semantics.
- **REJECT** separate child budgets as sufficient for shared-service limits, or session reset as history erasure.
- **REJECT** general semantic taint propagation, instantaneous global cancellation and guaranteed removal of already disclosed information.
- **REJECT** universal L3 hermetic builds, physical separation, formal proof, fixed reviewer counts or numeric equivalence to another standard. Stronger mechanisms must address a named failure.

## Schema and metadata ruling

Retain the frozen schema byte-for-byte. Its `proposed` record status and `wave1.5-proposed` format identifier remain valid; catalog acceptance is recorded separately. A supplementary `catalog-index.yaml` supplies family membership, explanatory classification and conditional dependency joins for navigation/validation. It neither changes the normative schema nor overrides a record's applicability or mandatory boundaries. Golden prerequisites written as Cnn family references resolve through this index.

## Conditional dependency index audit

The final index was checked against all seventeen property contracts and the sixteen historical families. A `prerequisite` edge names the actual path or claim that needs the other boundary; a `supporting` edge names non-gating producer, coordination or reciprocal case context. Generic “where applicable” conditions were replaced with named observations or transitions. CONFIG and ACCEPT, DATA and EGRESS, and AUTH and SECRET can be stage-ordered co-gates on one transition; the index is not a topological implementation order. The audit corrected effective CONFIG dependence for SUPPLY, added derived-grant admission to AUTH, actual process/queue fencing to REVOKE, sensitive remote evidence release to EVID, and restricted later-copy access to RETAIN. Event producers feed EVID without making complete upstream control conformance a prerequisite to recording an event; ASSURE consumes current substantive results without supplying their enforcement. VULN is Mixed because conventional report/patch practice is extended to actual loaded, queued and restored workflow reach and joined-claim invalidation, not because vulnerability management is novel.

## Review ledger

The [work plan](WAVE2-WORK-PLAN.md) preserves dependency order. Control-level review and bypass outcomes are recorded in [the adversarial review](CONTROL-ADVERSARIAL-REVIEW.md), evidence in [the evidence register](CONTROL-EVIDENCE-REGISTER.md), and final acceptance in [the decision](WAVE2-DECISION.md). Those records distinguish constructed reasoning, mechanical checks and deployment evidence.
