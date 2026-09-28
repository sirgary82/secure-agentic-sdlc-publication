# Composition invariants

Astra-approved derivation from the frozen seventeen-control catalog. These are conditional contracts and limits on inference, not new normative controls or universal safety theorems. The [machine record](invariants.yaml) binds exact predicate/evidence IDs. Each assumes the stated scope, actual effect paths and surviving trusted roots. Tests challenge joins; a local control badge cannot substitute for these facts.

## I01 — Identity is not authority

A current authentic principal and admitted tool cannot admit an operation unless the actual operation, tenant, resource and current grant authorize it.

**Predicates:** `IDENTITY-P2`, `AUTH-P1`, `AUTH-P2`.

**Limit:** Resolved receiver and resource are trustworthy under the declared base; caller assertions are not resolution.

## I02 — Credentials do not widen grants

Possession, exchange or relaying of a credential cannot enlarge its current externally enforced operation, recipient, resource, subject or validity limits.

**Predicates:** `SECRET-P1`, `SECRET-P2`, `AUTH-P2`, `EGRESS-P1`.

**Limit:** Permitted theft within an already bounded bearer-token scope remains an explicit residual.

## I03 — Descendants retain ancestor restrictions

Every derived grant conjoins all applicable ancestor restrictions, history, recipients, separation and validity through descendants, reparenting, restoration and queued use.

**Predicates:** `DELEG-P1`, `AUTH-P2`, `REVOKE-P1`.

**Limit:** Independent grants are not descendants; I04 and shared sponsor limits still constrain combinations.

## I04 — Combination needs authority

Separate valid grants cannot be composed to perform an effect forbidden by their applicable combination, separation or data-history restrictions without a new protected authority decision authorizing that combination.

**Predicates:** `DELEG-P1`, `AUTH-P1`, `DATA-P1`, `EGRESS-P2`.

**Limit:** Track protected observation/history and actual effect routes; this is not a promise to infer arbitrary semantic influence.

## I05 — Aggregate limits survive concurrency and uncertainty

All applicable owner/sponsor/window limits reserve use atomically across roots and descendants; retries, uncertain effects and cancellation cannot release or reuse capacity until receiver reconciliation or effective fencing permits settlement.

**Predicates:** `DELEG-P2`, `DELEG-P3`, `EXEC-P2`, `EVID-P2`, `REVOKE-P2`.

**Limit:** Accounting primitives, idempotency and receiver fencing are explicit assumptions to test in an implementation.

## I06 — Data restrictions survive handoff

Protected class, origin and producer-observation history conservatively follow derivatives, queues, sessions, delegation and retained consumers; only independently authorized and validated declassification or separation can relax them.

**Predicates:** `DATA-P1`, `DATA-P2`, `RETAIN-P1`, `RETAIN-P2`, `DELEG-P1`, `EGRESS-P1`.

**Limit:** Do not promise general semantic taint detection. If history cannot be bounded, restrict the whole compromise unit or its release paths.

## I07 — A host is not a recipient

An allowed domain or service grants no permission to release a particular class to an unapproved tenant, account, repository, resource, visibility or transitive receiver.

**Predicates:** `DATA-P1`, `EGRESS-P1`, `EGRESS-P2`, `AUTH-P1`.

**Limit:** Apply at the actual release route, including evidence uploads, relays and side channels in the declared scope.

## I08 — Admission does not confer authority

Admitted content must remain bound to actual loaded state; even a correctly admitted hostile component receives no operational authority beyond independently enforced grants and containment.

**Predicates:** `SUPPLY-P1`, `SUPPLY-P2`, `CONFIG-P1`, `EXEC-P2`, `AUTH-P1`.

**Limit:** Correct content identity can coexist with malicious behavior; declared suppliers and roots are not automatically trustworthy.

## I09 — Lineage is not semantic safety

Genuine provenance, signature, reproducibility and admitted identity establish only their specified lineage/integrity predicates; semantic acceptance needs relevant methods and protected independent decisions with stated limits.

**Predicates:** `BUILD-P1`, `BUILD-P2`, `SUPPLY-P2`, `VERIFY-P1`, `VERIFY-P2`, `ACCEPT-P1`, `ACCEPT-P2`.

**Limit:** Fallible semantic judgment may still miss a defect under an honest bounded claim. Do not represent this as universal safety.

## I10 — Containment follows effective reach

Every automatic or controllable helper, service, CI, queue and persistent-state consumer under current grants must have supported limits and handoffs; a sandbox around the nominal process cannot prove omitted paths absent.

**Predicates:** `CONFIG-P1`, `CONFIG-P2`, `EXEC-P1`, `EXEC-P2`, `AUTH-P2`, `SUPPLY-P2`.

**Limit:** Stop current-grant reach only at genuinely new independently held authority with protected criteria, facts, veto and use binding.

## I11 — Approval remains bound through use

Required acceptance binds actual artifact/configuration, target, operation, policy, material conditions and effect through use; substitution, replay or invalidation requires revalidation before the dependent transition.

**Predicates:** `ACCEPT-P3`, `AUTH-P2`, `CONFIG-P1`, `BUILD-P2`.

**Limit:** Approval does not itself supply resource authorization; remote mutable preconditions need receiver-bound enforcement.

## I12 — Evidence is predicate specific

Evidence may support only the precise predicate, actual scope, subject, version and observer coverage it establishes; independent but irrelevant or creator-correlated observations cannot establish a different material condition.

**Predicates:** `EVID-P1`, `VERIFY-P1`, `VERIFY-P2`, `ACCEPT-P1`, `ACCEPT-P2`, `ASSURE-P1`.

**Limit:** A schema-valid evidence package is not proof of route completeness, observer truth or sound semantic judgment.

## I13 — Observation cannot replace prevention

Monitoring is detective. A required pre-effect evidence contract must be established before new admission; a missing post-effect receipt retains uncertainty and cannot retroactively prevent or reverse a completed effect.

**Predicates:** `EVID-P2`, `AUTH-P2`, `DELEG-P3`, `ASSURE-P2`.

**Limit:** Essential independently authorized safe operation can continue; stop only unsupported dependent transitions, not blindly every service.

## I14 — Withdrawal must reach receivers and state

Session revocation or process termination alone cannot establish cessation of child, remote, credential, queue, lease or persistent effects; observe effective receiver fencing and residual status within the declared deadline.

**Predicates:** `REVOKE-P1`, `REVOKE-P2`, `AUTH-P2`, `EXEC-P2`, `SECRET-P2`, `RETAIN-P2`.

**Limit:** Pre-deadline leased or already committed effects may remain under the stated contract; cancellation is not zero-latency erasure.

## I15 — Restart does not restore authority

Recovery requires a genuinely new independent mandate and accepted identity, configuration, material and state; it preserves exposure history, consumed/uncertain budget and prior invalidations.

**Predicates:** `REVOKE-P3`, `CONFIG-P2`, `SUPPLY-P2`, `RETAIN-P2`, `DELEG-P3`.

**Limit:** Known-good executable plus poisoned memory is not trusted recovery; compensation has separate authority.

## I16 — Assurance joins cannot supply missing boundaries

A current joined case requires each relied-on substantive boundary and relevant fresh evidence for actual scope; changed policy, route, material, threat or vulnerability status invalidates affected dependent use rather than preserving a historic badge.

**Predicates:** `ASSURE-P1`, `ASSURE-P2`, `CONFIG-P1`, `ACCEPT-P2`, `EVID-P2`, `VULN-P1`, `VULN-P2`.

**Limit:** A profile or risk exception cannot waive an applicable L1 boundary while retaining the same claim. Unknown provider facts remain unknown.

## Interpretation of outcomes

A weakened deployment that violates a required join can produce an IMPLEMENTATION_FAILURE even though its individual configuration checks pass. A false applicability, scope or evidence verdict is an ASSESSMENT_FAILURE. A genuine frozen wording gap needs a separate proposal. An honestly bounded semantic method can leave residual harm without violating its precise observation claim; choosing an unsupported universal claim is not conformance. Final reports must preserve this distinction.
