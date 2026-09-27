# Golden control schema review

**Status:** Astra's [completed adversarial review](../research/notes/wave2/GOLDEN-CONTROL-ADVERSARIAL-REVIEW.md) and [golden milestone decision](../research/notes/wave2/GOLDEN-CONTROL-DECISION.md) accept this bounded drafting review and retain the frozen schema; no schema change was applied. Future version/tooling suggestions below require a separate explicit change decision. This review uses the eight [proposed golden records](golden/GOLDEN-CONTROLS.md), the frozen [control schema](control-schema.yaml), [Luna's validation results](../research/notes/wave2/validation/results.json) and the [source note](../research/notes/wave2/GOLDEN-CONTROL-EVIDENCE.md). The schema identifier `wave1.5-proposed` names the retained format; the records' `status: proposed` does not indicate catalog adoption or deployed effectiveness.

## What the eight records exercised

| Record | Primary domain | YAML lines | Material predicates / evidence objects | Required-member occurrences in one control* |
|---|---|---:|---:|---:|
| AUTH | D2 | 180 | 2 / 2 | 132 |
| EXEC | D4 | 186 | 2 / 2 | 137 |
| EGRESS | D5 | 178 | 2 / 2 | 132 |
| SUPPLY | D6 | 182 | 2 / 2 | 132 |
| ACCEPT | D7 | 205 | 3 / 3 | 153 |
| DELEG | D2 | 217 | 3 / 3 | 163 |
| REVOKE | D8 | 203 | 3 / 2 | 149 |
| EVID | D8 | 182 | 2 / 2 | 132 |

\*Luna's validator counts recursively required members with `$ref`/`allOf` resolved and duplicate required names per object deduplicated. The common wrapper adds two required members. The YAML files total **1,533 lines** for 19 predicates and 18 evidence objects. These counts describe authoring shape, not security strength. All eight passed syntax/schema, local ID and predicate/evidence reference, family and source-register checks; [adversarial review](../research/notes/wave2/GOLDEN-CONTROL-ADVERSARIAL-REVIEW.md) is complete. The main catalog remains empty.

## Fields that made decisions assessable

- `property` forced each author to name a bounded loss, adversary and surviving trusted base. That exposed an L3 drafting error: merely saying “stronger compromise” had no assessable meaning. The revised records now choose concrete cases such as compromised broker, resolver, collector or queue administration and name the independent roots that must survive.
- `predicates` plus `evidence_refs` kept distinct decisions visible. DELEG needed three predicates because grant attenuation, cross-root reservation and unknown-outcome settlement can fail separately. REVOKE needed three for future authority, observed cessation and restored-state acceptance. ACCEPT needed a predicate-specific relevant witness; a genuine receipt for one effect cannot prove a skipped test.
- `ownership` and `enforcement.points` prevented a family steward from claiming another domain's decision. EGRESS indexes D5 while D1 sets release policy. DELEG's one joined admission owner consumes D2 resource/sponsor limits and D4 accounting. REVOKE's D8 coordinator does not revoke a D2 credential by saying the process stopped.
- `bindings` made use-time state explicit: AUTH resolves the actual target, EGRESS rechecks visibility and sensitive-read history before queued release, SUPPLY joins admitted to loaded content, and ACCEPT binds the actual result or constrained generation contract through effect.
- `evidence` asks for producer, observation origin, compromise independence, procedure, acceptance criterion, freshness and missing behavior. This helped distinguish signed false worker output from a surviving receiver or local test observation. Positive, adversarial, tamper and outage paths could be written as future procedures without pretending tests had run.

## Repetition and authoring friction

The format requires 15 top-level control fields and 132–163 recursively required members per record in this sample. Several ideas recur in `objective`, `statement` and `property.outcome`; scope recurs in `property.scope`, `applicability.rule`, `bindings` and evidence coverage; ownership appears in the main owner map, each predicate, each enforcement point and each evidence object. This repetition caught contradictions during desk review, but it also produced long YAML files for a small set of claims. The short [human rendering](golden/GOLDEN-CONTROLS.md) offers a compact review view; no empirical reader-usability test was performed.

The scalar `evidence.supports` field accepts a comma-separated list of predicate IDs, whereas `predicate.evidence_refs` is an array. The schema accepts arbitrary nonempty text in `supports`; our semantic validator checked the exact local IDs in both directions. Typed dependency and predicate/evidence joins could be considered for a future version as a tooling improvement, with no new security axis; they do not change the frozen schema now. Likewise schema shape cannot prove a route inventory complete, a veto independent, or a receiver observation truthful.

Unquoted YAML flow-list prose initially parsed commas inside sentences as new items. The records were corrected to block lists, and the validator now checks the parsed values. This was a concrete authoring error that schema validity alone did not catch. Each list item should remain one coherent role, loss, requirement or assumption; a syntactically valid list of sentence fragments is hard to review or use in tooling.

| Record | Precision gained from fields | Repeated wording and unfilled deployment values | Per-assessment metadata to collect later |
|---|---|---|---|
| AUTH | Separate grant decision from complete route/use binding | Actor, target and grant recur in property, bindings and evidence; actual issuer, targets and consistency lease unknown | Effective route graph, grant/policy versions, receiver decision/effect receipts |
| EXEC | Separate graph scope from external confinement and D7 activation | Consumer/topology appears in scope, enforcement and evidence; actual OS, helper and CI settings unknown | Observed process ancestry, mounts, credentials, state imports and denied effects |
| EGRESS | D1 release, D2 operation and D5 actual recipient remain separate | Recipient/visibility appears in predicate, binding and tests; actual classifications, declassification and service ACLs unknown | Exposure history, recipient ownership/ACL, tested detector envelope and receipts |
| SUPPLY | Requested→resolved→materialized→loaded identity is explicit | Component identity repeats at each handoff; actual digest, loader custody and remote observability unknown | Admitted/loaded IDs, dependencies, protected cache state and invalidations |
| ACCEPT | Criteria, observation, veto and use binding are distinct per predicate | Owners and subject IDs recur; qualified reviewer, materiality and routine class are deployment choices | Criterion map, actual test execution, independent witness, approval and effect join |
| DELEG | Attenuation, cross-root aggregate admission and uncertain settlement are separate | Budget keys/use recur in property, enforcement and evidence; limits, windows and cost bounds are owner-set | Ledger/escrow state, actual receiver costs, fence and refund outcomes |
| REVOKE | Revocation, process/queue cessation and restored-state acceptance remain visible | Closure status recurs; deadline, leases, safe-operation and restore assets must be set | Last accepted/first denied effect, token audiences, outstanding jobs and quarantine receipts |
| EVID | Predicate-specific request/decision/actual joins and unknowns are explicit | Event IDs/origins recur; actual producer coverage, retention and privacy rules unknown | Source journals, local test witness, receiver receipts, gaps and reconciliation |

## Keep drafting rules apart from deployment facts

These drafts state **normative candidate contracts**: an enforcer must deny a forbidden operation, an observer must survive the declared compromise, and a missing mandatory witness blocks the dependent new transition. A later assessor must complete the shared C01/C16 record with **deployment facts**: workflow scope and named principals, exact grants/targets/effective configuration, losses and trusted base, material data policy and recipients, budget keys/limits/windows, evidence freshness/retention, revocation deadlines, lease bounds, actual receipts, measured residuals and accepted exceptions. The eight samples do not themselves satisfy every applicable family prerequisite; absent required facts or evidence withhold dependent claims. None of those values was invented for these records. Where a remote service cannot support immutable loaded identity, actual recipient checking, fencing or reliable receipt, the control narrows its claim or restricts that path.

The schema's `references` field held registered primary source IDs, locators, relationships and limits. It made it possible to say that RFC 8693 supplies delegation vocabulary but not cross-root accounting; NASA discusses independence but not this framework's per-predicate rule; and NIST audit controls do not make telemetry truthful. Nineteen source references in Luna's validation resolved to the register. Source links justify design choices and threat cases; they are not runtime conformance evidence.

## Granularity and later review

The eight records are coherent golden coverage samples, not a disposition of the full sixteen families. DELEG is intentionally one bounded aggregate-admission property even though D2 budget policy and D4 accounting remain distinct decisions. REVOKE keeps coordinated cessation and trusted restoration in one recovery contract; a future catalog may split them if implementations require separate assessment. C13 exact consequential-use binding remains an explicit interface in AUTH and ACCEPT, not a ninth golden record. A later catalog split should preserve the family and original-candidate trace and be justified by a distinct claim/owner/evidence boundary.

## Practical use and future version questions

The schema was practical for a bounded eight-control sample because it gave each assessor a trace from threat to owner, enforcer, procedure and acceptance criterion. The cost is 1,533 YAML lines plus a human reading copy. A full catalog would benefit from authoring templates, automated field/cross-reference checks and generated reviewer views; this desk review did not measure human readability in use. Each proposed procedure has an observable pass/fail or unknown condition, such as actual receiver denial, changed loaded identity, over-limit reservation refusal or blocked stale approval. Assessors still need to judge whether route inventories, compromise independence, semantic test relevance and deployment bounds are truthful; shape checks cannot decide those questions.

For a **future schema/tooling version only**, consider typed `evidence.supports` and family dependency joins so referential integrity is native, and a separate assessment-instance record for actual configuration, principals, bounds, evidence outcomes and exceptions. Keep control requirements and per-deployment observations distinct. These recommendations would need a separate explicit version and architecture-change decision; they are not a new security axis or a change applied to the frozen v0.1 schema. For this milestone, retain the frozen shape and separate human reading copy. Before any adoption or implementation claim, review route/state coverage, owner independence, applicability, source limits and actual evidence under the named adversary. A valid YAML record is only a well-formed proposed requirement.
