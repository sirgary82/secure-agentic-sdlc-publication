# Future assessment model requirements

**Boundary:** requirements captured during Wave 2, not a commercial assessment implementation or completed deployment assessment. The frozen architecture and normative catalog govern security semantics.

## Profile decisions require accountable humans

A named workflow owner joins the record. Resource, data, authorization, execution, acceptance, evidence and response owners retain their distinct decisions. Record the human authority behind classifications, permitted recipients/operations, consequence limits, autonomy, stronger compromise assumptions, assurance selection and accepted residuals. A generated recommendation or another agent's agreement is not that authority.

Implementation complexity, staffing, operational burden, cost tolerance and available budget are profile constraints. They may motivate a narrower workflow or lower exposure. A profile may scope permitted reach, but cannot weaken an applicable control's L1 minimum or relabel a declared compromised actor as trusted to claim conformance. L2 strengthens protection for the same scoped property; L3 additionally states a stronger compromise or failure assumption and surviving roots. Humans choose a proportionate supported level; a higher level is not universally the correct business choice.

## Instance identity and scope

Bind each assessment to a catalog revision and control IDs; workflow and accountable owners; repositories, systems, providers and tenant/resource identities; effective configuration; data classes; grant lineages and typed authority edges; direct, transitive and delayed consumers; state stores and retention; operational lifetime; losses; adversary powers and remaining trusted roots.

Separate a control's applicability decision from its result. An absent route needs evidence that it cannot be reached through alternate credentials, helpers, queues, restored state or later privileged consumers. Lifecycle and A0–A3 tags are navigation cues. They do not waive obligations or confer operations.

## Evidence instances

Each observed artifact should name the normative evidence requirement and predicates it supports; actual producer/observer/consumer; authenticated subject, target and version; collection method and time; coverage and limits; actual result; storage/access protection; invalidating events and expiry. Protect sensitive source, secrets, prompts and identifiers in the evidence itself.

Record configured intentions separately from effective loaded state and actual receiver effects. A screenshot, policy document, signed worker transcript or scanner pass alone cannot establish complete mediation, truthful local execution, recipient identity or semantic safety. Show which observer survives each declared compromise; record shared infrastructure and correlated failures rather than counting reviewers.

The catalog specifies required procedures and acceptance rules. Actual budgets, windows, freshness bounds, revocation deadlines, retention periods and observed latencies belong here with an owner-approved rationale. No universal numerical threshold is implied by an unfilled field in a control.

## Results, exceptions and change

Retain at least satisfied, failed, unknown and authorized-exception outcomes. Do not average away a failed material predicate. An exception records its approving authority, narrower scope, compensating restrictions, expiry and residual risk; it cannot waive a mandatory boundary while preserving the dependent claim.

Track dependencies and the effect of missing evidence on dependent transitions. Distinguish blocking a new effect from interrupting separately authorized essential service. Invalidating changes include effective routes, tools, policy, targets/recipients, grants, classification, trusted base, criteria, loaded materials and restored state. Reassess affected properties before relying on them again.

Keep revocation, process termination, queued-work fencing, credential withdrawal, state quarantine and trusted restoration as distinct observed outcomes. Unknown committed effects remain unknown until reconciled; evidence collection does not reverse an irreversible disclosure or refund consumed capacity.

## Future tooling requirements

- Preserve versioned normative records and stable IDs; never silently overwrite an earlier assessment's meaning.
- Resolve control dependencies and predicate/evidence joins; report missing or contradictory records.
- Require approval for substantive profile decisions and for deployment actions; an assessment agent's recommendation is not remediation authority.
- Give collectors bounded read/execute authority and contain their tools, test payloads and evidence routes. Assessment tooling is part of the assessed attack surface.
- Preserve observations and their limits; show coverage gaps and stale evidence without manufacturing pass results.
- Render a concise human view with access to the full technical record. Measure usability with assessors before claiming it is usable in practice.

These requirements leave API shape, storage, deployment integration, engagement methodology and service packaging for separately authorized later work.
