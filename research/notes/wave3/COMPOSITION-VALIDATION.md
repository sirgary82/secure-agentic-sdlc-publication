# Composition validation

## Subject and method

The seventeen frozen normative controls, their 135 conditional dependency joins and architecture are the subject under test. Wave 3 adds derived models and assessment artifacts, not new normative rules. Exact source and freeze hashes are checked separately from security reasoning.

Sixteen invariants were derived from existing predicates. Twenty-five constructed end-to-end adversarial traces cross multiple controls and include the twenty-four required classes. X25 adds a distinct knowledge-change transition: adverse vulnerability information can invalidate an unchanged component/configuration. Each trace records a locally valid initial slice, the changed effect, required join and evidence, expected restriction, bounded residual and one primary classification for its deliberately weakened case.

The traces do not assert that all controls remain satisfied while a required join is missing. That would assume the desired conclusion. The review instead asks whether the actual frozen wording requires the missing join for the affected scope. Where it does, missing enforcement is an implementation failure; a false claim about scope, relevance or sufficiency is an assessment failure. A normative defect would require wording that permits the unsafe transition despite full applicable conformance.

## Constructed outcomes

The reviewed corpus attributes 19 weakened cases to **IMPLEMENTATION_FAILURE** and 6 to **ASSESSMENT_FAILURE**. None presently demonstrates a control, schema or architecture defect in the frozen subject. These are reasoned classifications of constructed cases, not incident counts, frequencies or actual product exploit results. The machine master and register preserve each case.

Provider opacity is an **EVIDENCE_LIMITATION** when honestly recorded. X21's successful paper bypass is primarily an assessment failure because it incorrectly promotes inadequate provider evidence to support. Bounded semantic tests can also miss harmful behavior without violating the precise tested property; X08 distinguishes that residual from an assessor asserting universal safety.

## Decisive joins

- Identity and protected credentials never supply the missing operation/resource grant. Actual receivers, aliases and policy epochs must join authorization through use.
- Separate grants do not erase prior observation or sponsor obligations. Private-read/public-write, descendants, independent roots and uncertain retries require common history and aggregate accounting.
- An agent sandbox does not cover a helper, CI event, service relay or later state consumer by implication. A new grant boundary needs real independent authority and a veto, not an edge label.
- Correct loaded identity and correct provenance constrain substitution. They do not establish benign behavior or material semantic requirements.
- Acceptance requires relevant predicate evidence about the same actual subject/effect. Different models, signatures or scanners cannot make irrelevant or common-root observations sufficient.
- Revocation, termination and recovery have different effects. Unknown settlement, already disclosed information and bounded pre-cessation activity survive as explicit residuals; restart cannot reset grants, history or budgets.
- New policy/configuration, route, observer or adverse knowledge invalidates dependent use. A previously true joined case cannot fill a now-missing substantive boundary.

## Executable projection method

The six finite reference models cover selected aspects of the constructed traces. They include allowed cases, prohibited final effects, explicit state/graph/accounting transitions and weakened implementations with counterexamples. Model review rejected constant denial of indirect routes, an oracle that called its own decision function, literal unchanged recovery state and an outcome observer that knew a hidden commit bit. Those would have overstated test strength. The revised code and generated result identify the exact domains, witness paths and limits.

Read [finite-model-results.json](validation/finite-model-results.json) for current reproducible counts, and [the model source](../../../composition/validation/finite_models.py) for its assumptions. No complete W3-X scenario is executed against a product. Reference models are illustrative implementations of stated contracts; passing them cannot establish real enforcement, discovery completeness, observer honesty, arbitrary semantic safety or distributed-system correctness.

## Coverage and residual limits

[Per-control coverage](../../../composition/CONTROL-COMPOSITION-COVERAGE.md) joins attacks, invariants, profiles, conditional dependencies, evidence and shared roots for all seventeen controls. [Common-cause analysis](../../../composition/COMMON-CAUSE-FAILURES.md) names seventeen shared roots. One strongly connected dependency component is expected: staging and reacceptance govern the joins rather than a DAG.

Remaining uncertainty includes complete route/state discovery, actual service idempotency/fencing, provider internals, independent root custody, quality of semantic requirements, competent human decisions and real fault-injection outcomes. None is converted into a positive deployment result. A property dependent on missing observations remains unknown or unsupported and its new effect path is restricted.
