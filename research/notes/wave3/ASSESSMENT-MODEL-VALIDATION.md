# Assessment model validation

## What the model represents

The new Wave 3 assessment schema binds deployment facts to the unchanged normative control and predicate IDs. It keeps human profile decisions, actual scope, authority, execution/data/network/state paths, component identities, budgets, common roots, enforcement, observations, tests, findings and owner decisions separate. It does not restate the seventeen requirements or replace them with a percentage score.

Four explicitly synthetic instances illustrate the four worked profiles. Their target L1/L2/L3 choices are not measured assurance. Each contains a narrow supported finite identity predicate at L1, complete predicate and conditional-dependency decisions, unresolved workflow facts, and restrictions on dependent effects. The high-security example retains unknown outcomes for all seventeen planned L3 challenges. The hardened example includes a constructed failed recipient test. No example claims production observations or certification.

## Decisions resolved during review

- **Profile exclusion versus actual absence:** conditional BUILD N/A in a target profile does not establish absence in an open assessment instance. Unexamined delayed paths leave actual applicability UNKNOWN.
- **Credential custody:** keeping keys out of the worker is a protected boundary, not sufficient reason to exclude SECRET for issuer, mirror, evidence or administration custody.
- **Whole predicate versus one test:** supported IDENTITY-P1 is restricted to the finite enrolled identities and protected receiver expectations of its fixture. It does not establish withdrawal, all relying boundaries, other predicates or the overall workflow.
- **Enforcement versus evidence:** per-control enforcer bindings identify what maintains the property; level-basis facts explain the selected protection/evidence strength. A log or a valid schema cannot replace those mechanisms.
- **All conditional joins:** every exact catalog condition receives an activated, not-activated or unknown decision. Omission is not nonactivation; evidence is needed for a nonactivation assertion.
- **Bound approval:** a new independent grant needs protected criteria, actual subject/target, separate authority, a real veto, through-use binding and alternate-route evidence. A graph label cannot terminate reach by itself.
- **L3 at the predicate level:** an individual L3-supported row needs its control-specific challenged function, surviving roots and current challenge evidence; an overall partial result cannot hide an overstated individual result.
- **No waiver by exception:** an exception may narrow the workflow or preserve a bounded residual. It cannot turn an absent applicable boundary into support.

These are revisions to new Wave 3 draft artifacts, not modifications or proposed changes to the frozen control schema, controls or architecture.

## Validation layers

1. Draft 2020-12 JSON Schema validates record shape, required fields, enum values and local conditions.
2. The semantic validator resolves typed IDs, all seventeen controls and all normative predicates, complete exact dependency decisions, evidence/predicate correspondence, subject/target/operation/version binding, freshness at the declared assessment snapshot, test outcomes, declared compromised observers, per-control L3 challenges and supported-claim consistency.
3. Negative mutations challenge missing or substituted scope, stale/proposed evidence, missing enforcement, invalid N/A, skipped dependencies, missing L3 challenge, unsupported promotion, fake independent authorization and dangling IDs. Positive finite fixtures prevent a reject-everything validator from appearing useful.
4. Wave 3 repository checks preserve frozen bytes and source provenance, validate graph/scenario/profile references and local links, and reproduce generated views and examples.

Run the commands recorded in [validation instructions](validation/README.md). Final machine results are in this directory's validation artifacts. A successful record-validation result means that modeled joins pass those checks; it is not a supported security verdict.

## Limits and required judgment

The validator treats declared scope, timestamps, IDs, observer custody and owner facts as inputs. It cannot authenticate them simply by parsing the record. Freshness is evaluated at `last_checked_at`; an old snapshot is not permission for a new effect. Actual use needs current invalidation/event checks and an authenticated assessment time. Semantic relevance, completeness of routes/copies, competence and mandate of an approver, provider contracts, physical/common administration roots and acceptable business residuals still require external evidence and accountable judgment.

One instance names a workflow scope. Narrower supported work should be represented with a genuinely narrower scope and its own applicable joins, not by selecting favorable predicates from an unresolved wider instance. The current conservative whole-workflow support check may reject broad records that mix independently separable scopes; splitting such an assessment is preferable to weakening the gate.

The representation is adequate for bounded assessment instances and future machine assistance. It is not an assessment product, runtime authorization engine, complete graph-discovery algorithm or guarantee of truthful evidence.

## Final adversarial closure

The fresh review found six groups of false-acceptance defects in the new assessment tooling; root closure found a seventh involving a compromised scope observer. These were corrected in the draft layer. No frozen control, normative schema or architecture edit was needed. Catalog revision, current exact enforcer scope, owner-decision purpose, graph-bound absence/nonactivation, L3 fault/predicate evidence, compromised observation roots and active exception expiry are now checked explicitly.

All 51 assessment regression tests passed. The independent root replay records 27 baseline/current/adaptive records, including schema-aware attacks and positive finite counterparts. See the [red-team report](FINAL-COMPOSITION-RED-TEAM.md) and [machine results](validation/assessment-redteam-results.json). Main examples remain partial rather than being promoted to whole-workflow support. Validator and schema fingerprints bind the replay to the reviewed implementation.

## Instruction recheck addendum

F08 added explicit inventory binding for retained-state objects, authority edges and grants in absence/nonactivation scope proofs. The current suite passes 52 assessment tests, including six object-addition combinations under one parameterized test, and the replay contains 30 records. See [the recheck](INSTRUCTION-RECHECK.md) for reproduction and phase coverage. The original closure counts above describe the earlier commit.
