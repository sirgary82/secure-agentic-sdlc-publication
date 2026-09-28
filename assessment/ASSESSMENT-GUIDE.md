# Use the Wave 3 assessment instance

**Status:** Draft, vendor-neutral record format. [The schema](assessment-schema.yaml) describes deployment facts and results; the [frozen control catalog](../controls/controls.yaml) supplies normative requirements. Schema validity is neither evidence truth nor compliance. The four files in [examples](examples/) are explicitly synthetic illustrations.

## Create the record

1. Name one workflow, loss set, lifetime, catalog revision and accountable owner. Record human profile choices in `profile_decisions`: permitted effects, data classes, target assurance, scope reductions, burden and decision authority. Do not let an assessment agent appoint itself as owner or receive remediation/production rights.
2. Record actual configured **and effective** versions, identities, grants and typed authority edges. The edge types distinguish derivation, invocation, trigger, data/state and independent authorization. An `independent_authorization` edge must reference a separately held grant and protected criterion, actual subject/target, surviving observations, veto, through-use binding and alternate-route evidence. Its label alone cannot truncate current reach. Standing automated approval remains reachable A3; missing new-grant facts are UNKNOWN.
3. Inventory automatic, controllable and delayed execution, data, network and retained-state paths. Identify actual receiver, tenant/account, loaded material, credentials, data class/history, enforcers, observers, failure rule and status. An `ABSENT_SUPPORTED` route needs negative evidence spanning alternate credentials, helpers, queues and restore; an unknown consequential edge blocks the dependent absence/capability claim.
4. Record shared roots with CC01–CC17 and actual deployment functions. For L3, name each applicable control's added compromised function, surviving roots and challenge result. Another log, model or account administered by the same compromised root is not independent.
5. For **each of all 17** controls decide applicability independently of result. For every APPLICABLE control enumerate **all** of its normative predicates, even UNKNOWN. `NOT APPLICABLE` needs exact scope and route-absence evidence. Evaluate conditional index dependencies against actual reach and preserve their exact source, target, kind and `when`; a supporting edge cannot replace a mandatory prerequisite.
6. Bind each evidence item to catalog E/P IDs, actual subject/target/operation/version, producer and observer, time/freshness, coverage, method, result, limits, custody and invalidators. `SUPPORTED` means the entire named predicate is established for the stated finite scope and adversary, not one convenient conjunct or test. A synthetic fixture supports only its explicit finite modeled scope. `PROPOSED_ONLY` never supplies observation. Signed executor narration can be authentic and false; receiver effect needs a surviving receiver witness.
7. Keep findings, owner decisions, exceptions, residuals and invalidators explicit. A consequential decision needs an authentic competent owner with an actual veto; a name or `accepted: true` field is not proof of authority. A risk exception narrows scope or records residuals but cannot waive a mandatory L1 boundary for the same claim. A `PARTIALLY SUPPORTED`, `UNSUPPORTED` or `UNKNOWN` predicate blocks its unsupported dependent new path. Previously committed disclosure or capacity remains residual and uncertain post-effect outcomes remain reserved until receiver reconciliation.
8. The overall `claim` is a scoped join. It cannot be `SUPPORTED` if any relied-on predicate or dependency is failed, unknown, stale or omitted, or an unknown consequential edge remains. A partial claim names exactly which safe operation continues under separate valid controls. Review after route, grant, target, data class, component, provider, criterion, evidence source, trusted base, vulnerability report, recovery state or owner decision changes.

## Outcome meanings

| Outcome | Assessment meaning |
|---|---|
| `SUPPORTED` | Entire named predicate has current relevant evidence under the exact stated finite scope, assumptions and subject. |
| `PARTIALLY SUPPORTED` | Some conjuncts or routes have support; unsupported dependent effects remain blocked. |
| `UNSUPPORTED` | Evidence establishes a failed mandatory condition or a relevant negative test. |
| `NOT APPLICABLE` | The property is outside the demonstrated actual scope; absence has specific evidence. |
| `UNKNOWN` | Required scope, truth, freshness, observation or effect is unresolved; no positive dependent claim follows. |

No percentage, generic risk tier or target level substitutes for these outcomes. L1 already needs all applicable boundaries. L2 reduces exposure and shared state for the same property. L3 adds explicit compromised-function tests with surviving roots. The assessment contains deployment-set budgets, windows, revocation deadlines and retention bounds; the catalog does not prescribe universal values.

## What the schema can and cannot check

JSON Schema Draft 2020-12 checks types, required fields, enums and some local conditional shape. The companion semantic validator checks exact frozen IDs, all predicates and dependency decisions, typed references, evidence freshness and scope joins, observed enforcer binding, L3 challenges and supported-claim consistency. Run it on the four base example files; `*-fixture.yaml` files are referenced evidence artifacts, not complete assessment instances. Humans still judge materiality, owner competence, semantic test relevance, provider contracts and acceptable residual harm. Collectors need bounded read/test/evidence access, not automatic management authority. A schema-valid green record about the wrong resource is still wrong.

## Purpose and scope checks introduced by the final red team

Use `context.workflow_ref` for the actual named workflow, independently of its display name. The supported catalog revision is pinned to the freeze manifest. A profile selection decision cannot double as an assurance acceptance: `decision_purpose` and the subject, target, loss, transition, version and assurance scope must match the use. Active exceptions need an unexpired accepted decision; historical exceptions retain their explicit status.

For N/A or a dependency's `NOT ACTIVATED` result, record a `scope_challenges` entry. It binds the exact excluded control or conditional dependency to a subject, target, operation, version, owner decision, test and all declared execution/data/network paths. Its proof has an explicit `ABSENCE` or `CONDITION_NONACTIVATION` purpose and a current surviving observer. Enrollment proof does not become route-absence proof by changing a label. Synthetic scope proofs also reference a graph fixture containing the declared paths. These checks detect record contradictions; an independently assessed inventory is still required to establish that real routes were not omitted.

L3 proof must bind the actual control predicates, challenged function, surviving roots and test scope. Supported challenges require an empty `gaps` list and current relevant challenge evidence. A compromised or wrong-version enforcer cannot support the same predicate. The four base examples intentionally retain unresolved workflow facts; positive fault/scope fixtures in the tests only demonstrate the record format over constructed finite facts.
