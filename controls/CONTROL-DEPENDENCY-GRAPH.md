# Control dependency graph

The [catalog index](catalog-index.yaml) contains conditional, machine-readable edges. The [catalog](CONTROL-CATALOG.md) and family views explain them. The index cannot waive a normative prerequisite or override a control's applicability rule. A prerequisite edge means the dependent transition must establish that property when its stated condition holds. A supporting edge means a non-gating reference or reciprocal review input, not an optional version of a mandatory boundary.

## Decision flow

```mermaid
flowchart TD
    Scope["CONFIG: effective configuration and topology"] --> Identity["IDENTITY / SECRET: principal and credential custody"]
    Identity --> Authority["AUTH / DELEG: operations and aggregate effects"]
    Data["DATA / RETAIN: observation, processing and lifetime"] --> Routes["EGRESS: actual recipients and routes"]
    Authority --> Execution["EXEC: complete execution boundary and state consumers"]
    Routes --> Execution
    Materials["SUPPLY: admitted to loaded material"] --> Execution
    Execution --> Build["BUILD: actual derivation and transfer"]
    Verify["VERIFY: threat-relevant verification coverage"] --> Accept["ACCEPT: predicate-specific independent acceptance"]
    Build --> Accept
    Accept --> Use["Bound use under current AUTH"]
    Evidence["EVID: protected relevant observations"] --> Accept
    Response["VULN / REVOKE: adverse findings, withdrawal and recovery"] --> Scope
    Joined["ASSURE: current scoped argument and invalidation"] --> Use
```

This is a reading aid, not a prescribed product topology, complete edge list or rollout order. CONFIG, DATA, SUPPLY, EVID and ASSURE also depend on protected decisions and observations elsewhere. Family documents preserve those joins.

## Cycles and secure bootstrap

Several requirements are intentionally reciprocal: CONFIG applies ACCEPT's composition decision while ACCEPT consumes effective configuration facts; IDENTITY depends on protected issuer configuration while configuration administration needs authentic identity; EVID observes gates that also require evidence; ASSURE joins the properties on which its own gate relies. These are dependencies between decisions at different transitions, not permission to enable a workflow before its prerequisites exist.

1. A trusted administrative process establishes issuer, policy, acceptance and observation roots and the constrained staging environment. Name these roots and their assumptions. They receive conventional protection and are outside ordinary model administration.
2. Resolve candidate material and configuration within that previously authorized staging boundary. Installation, discovery, inspection and test execution remain constrained. Candidate staging does not confer the final workflow's privileges.
3. Obtain actual material/configuration observations and required tests, then the affected owners' decisions and D7 acceptance of the assembled workflow. Missing mandatory evidence prevents promotion.
4. Activate only the bound accepted version, under the grants and receiver limits actually assessed. Protected use-time checks preserve the binding; stale approvals cannot activate a changed version.
5. Maintain witness health, change invalidation and separately authorized recovery. A task cannot bootstrap trust from its own unsupported logs or a case document.

## Shared enforcers and witnesses

One implementation can enforce several properties: a resource gateway can apply identity, authority, budget and recipient rules; a launcher can check configuration, loaded identity and execution limits; a release gate can consume lineage, verification, acceptance and current authority. Each predicate still needs its own pass/fail/unknown outcome and relevant evidence. A single passing gateway test does not establish every rule it supposedly implements.

Evidence reuse is acceptable when subject, scope, freshness and compromise independence match. A receiver receipt can support the effect it observed; it cannot establish an unrelated local security test. A signed provenance object can support lineage; it cannot establish benign semantics. Shared storage, administration, clocks, resolvers or policy roots create correlated failure even if controls or reviewers have different names.

## Unsafe combinations to retain for later review

| Apparently valid pieces | Composition failure | Required join in this catalog |
|---|---|---|
| Valid identity plus approved tool | Wrong operation, task, target or recipient | IDENTITY/SECRET → AUTH; EGRESS and ACCEPT where applicable |
| Private read plus independently valid public write | Sensitive history crosses grants or sessions | DATA → EGRESS; AUTH/DELEG preserve history and combination restrictions |
| Admitted component plus sandboxed agent | Installer, helper, scanner or later CI obtains unassessed privilege | SUPPLY + CONFIG + EXEC; D7 composition acceptance before activation |
| Signed output plus independent reviewer | Reviewer sees another artifact, irrelevant evidence or poisoned summary | BUILD + VERIFY + ACCEPT + EVID, bound through actual use |
| Separately permitted children or root tasks | Shared service/sponsor budget exceeded | DELEG accounts across every applicable aggregate scope |
| Cancelled task plus expired local credential | Remote token, lease, queued work or restored state survives | REVOKE with AUTH/DELEG/EXEC/SECRET and actual receiver evidence |
| Good controls plus current case badge | Changed dependency invalidates the case without blocking dependent use | ASSURE + CONFIG + EVID, with actual transition invalidation |

These joins are drafting and catalog-coherence checks. The full post-Wave-2 cross-control attack review is deferred to separately authorized Wave 3. They do not constitute deployment testing.

<!-- catalog-dependency-tables -->
