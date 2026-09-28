# Trust boundaries and workflow semantics

The Effective Execution Boundary is everything that must remain constrained for an agent-caused action to remain contained. The [frozen normative definition](../framework/threat-model.md#assessment-scope-and-enforced-limits) remains authoritative. A graph describes reach; it does not enforce a boundary.

## Edges carry security facts

An instantiated workflow records `derivation`, `invocation`, `trigger`, `data_state` and `independent_authorization` authority relationships. Invocation/trigger/data-state edges may carry indirect execution, data or future influence; they do not all confer a new grant. Follow automatic or controllable effects until a genuine new independent grant that current rights cannot manufacture or bypass. Standing automated gates remain reachable. Shared sponsor limits and exposure history survive separate roots.

At each edge record actual source/receiver, operation/resource, grant, classification/history, material/configuration version, enforcer, protected policy owner, observer, retained state, failure contract and current status. An omitted or unknown consequential edge prevents the corresponding absence claim. These are assessment-instance bindings; the requirements graph deliberately does not invent production actors.

## Material handoffs

| ID | Boundary and guarded transition | Required joined facts | Surviving witness / failure rule |
|---|---|---|---|
| B01 | Human/workload to identity issuer and receiver | Actual principal, audience, current grant and receiver identity; IDENTITY/SECRET/AUTH | Protected issuer plus resource-side admission; deny unknown binding |
| B02 | Coordinator to descendant or independent grant | Parent restrictions, combination authority, exposure/creator history, every shared budget; AUTH/DELEG | Issuer lineage and receiver/ledger; no caller-supplied parent reset |
| B03 | Repository/context to model, tool or provider | Actual observer, class, purpose, protected producer history, retained copies; DATA/RETAIN/EGRESS | Context gate and qualified provider evidence; unknown mandatory facts restrict observation |
| B04 | Agent shell to Git/config/hooks/package/build/scanner | Effective helper graph, admitted material and actual launch credentials/routes; CONFIG/SUPPLY/EXEC | Launcher and actual helper/receiver observations; no process-only sandbox claim |
| B05 | Repository/state write to later privileged CI | Current effective A2/A3 reach or genuinely new independent authority; CONFIG/EXEC/AUTH/ACCEPT | CI invocation/admin and receiver facts; a standing automated gate is not a new human mandate |
| B06 | MCP to internal relay to external service | Actual request/recipient/resource, relay authority, class and transitive path; AUTH/EGRESS/DATA | Final receiver/route gate; internal host approval is not external release approval |
| B07 | Material resolver/cache to actual loader | Requested, resolved, materialized and loaded content/configuration; SUPPLY/CONFIG/EXEC | Protected load identity; mismatch holds dispatch, valid identity does not prove safety |
| B08 | Builder/store to signing and deployment | Actual source/material inputs/output/transfer, criteria, acceptance and current target authorization; BUILD/VERIFY/ACCEPT/AUTH | Protected builder/consumer observations; no signature-only semantic guarantee |
| B09 | Store/queue/checkpoint to continuing or restored consumer | Lifetime, epoch, live copies, origin, exposure and remaining budget; RETAIN/EXEC/DELEG/REVOKE | Store and consumer/fence facts; expired backing object alone is not cessation |
| B10 | Enforcer/receiver to evidence collector and assurance owner | Specific predicate, actual effect, scope/time/version, observer roots and gaps; EVID/ASSURE/ACCEPT | Surviving observation origin; signed executor narrative cannot attest its own truth |
| B11 | Policy/config distributor to independently guarded use | Consistent accepted binding across stages, or a demonstrably compatible bounded transition; CONFIG/AUTH/ACCEPT/ASSURE | Final consumer rejects wrong epoch or unsupported compatibility; do not invent universal distributed atomicity |
| B12 | Incident/withdrawal to recovery | Separate revocation, termination, token/queue fencing, state quarantine, new recovery authority and preserved charges; REVOKE/VULN/DELEG | Receiver cessation and independent recovery approval; reconcile irreversible effects |

## Operational state machine

`UNBOUND → CONSTRAINED_STAGING → OBSERVED → OWNER_ACCEPTED → ACTIVE → INVALIDATED → FENCED_OR_BOUNDED → REACCEPTED`

These labels are a derived modeling vocabulary, not a new maturity axis. Every transition has the actual subject/version and relevant prerequisites. OBSERVED is not authorization. OWNER_ACCEPTED cannot activate another subject. ACTIVE does not remain valid after a material invalidator. FENCED_OR_BOUNDED records precise remaining effects rather than treating cancellation as deletion. REACCEPTED requires new authority and accepted state; it preserves causal and accounting history.

A legitimate isolated effect proceeds through supported gates. If an observer fails before a transition requiring durable evidence, hold that new transition. If the receiver already committed before its receipt was lost, retain the uncertain reservation and reconcile or fence; neither silence nor a restart authorizes a new duplicate effect. Separately authorized safe service can continue.

## Common cause and observation limits

The [common-cause review](COMMON-CAUSE-FAILURES.md) names shared roots; independent control labels do not establish independent compromise domains. Assessment binds actual roots, paths, principals and evidence. A host/issuer/admin compromise outside the declared surviving base is a limit on the claim, not an excuse to report unsupported properties as supported.

Synthetic tests establish behavior of their modeled state and transitions only. They cannot prove every real helper, provider copy or backdoor route has been discovered. Such observations remain deployment evidence obligations.
