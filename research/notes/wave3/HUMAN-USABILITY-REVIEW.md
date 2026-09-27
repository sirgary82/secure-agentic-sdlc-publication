# Human usability review

## Method and limits

Astra performed an editorial security-architect walkthrough of the four worked profiles, selection guide, frozen human catalog and assessment representation. This is not a participant study, timed usability experiment or evidence that a particular organization can implement the designs. Normative architecture and controls were not rewritten for readability.

## Four-profile walkthrough

| Question | Standard enterprise L1 | Hardened enterprise L2 | High-security product L3 | Local/isolated L2 |
|---|---|---|---|---|
| What is protected? | Confidential enterprise source; no production effect | IP/customer context and bounded internal APIs | Restricted product source, release integrity and high-consequence targets | Sensitive local source and controlled imports/exports |
| Which controls and why? | All workflow controls; BUILD requires an actual promotion/delivery path | Same substantive boundaries with tighter exposure and custody | All seventeen, including build/sign/release delivery | Local execution and retained state still need the full applicable boundaries; locality does not waive credentials or egress |
| Which joins activate? | Source observation → task execution → PR/low-trust CI; independent later use | Fixed MCP routes, provider recipients, sponsor budgets and internal-service effects | Build identity → relevant acceptance → final signing/deploy authorization; vulnerable live consumers → response | Package ingress → loaded state → local execution; state expiry → live consumers; separately authorized export |
| What is L1? | Complete boundary for each named property, with route absence demonstrated | Every required L1 boundary remains | Every required L1 boundary remains | Every required L1 boundary remains despite offline operation |
| What changes at L2? | Less ambient authority, fewer mutable routes and shared stores | These reductions are the target design | These reductions precede stronger fault challenges | Locality may reduce external reach; separate gates and custody still required |
| What changes at L3? | A new control-specific formerly trusted function must be challenged | State which compromised function the property survives | Per-control fault, surviving root and observable failure test are explicit | A local administrator controlling gate and witness is a common root; independent survival cannot be presumed |
| What evidence? | Actual grants/targets, scoped tests, receiver outcomes, no privileged route | Those plus fixed route/load identities, state boundaries and centralized effective-policy observations | Those plus control-specific fault injection and independently surviving observations | Ingress/load identity, local process/environment/network coverage, expiry/re-entry and export decisions |
| Deployment values? | Repositories, accounts, actors, routes, limits, retention, owners | Also MCP relay recipients, provider processing and policy epochs | Also signers, exact release consumers, fault roots and independent veto | Also hardware/admin custody, package mirror, local context and export channel |
| What remains unknown? | Actual enforcement and completeness until observed | Same, including provider/internal-service behavior | Same, plus whether claimed roots really survive compromise | Same, including covert/unlisted paths and retained copies |
| If cost is too high? | Reduce source reach or A2/PR authority; do not waive a gate | Remove MCP/general egress/persistence or narrow task scope | Remove agent release authority; withhold unsupported L3 predicates | Remove export/credential/persistence paths or narrow local task scope |

## Presentation findings and recommendations

1. **Capability is about effects.** “Coding agent” obscures A3 PR actions and delayed CI reach. Keep the effect list beside A0–A3 labels; never substitute a product's marketing category.
2. **A target profile is not a result.** Put “constructed target; not deployment assurance” at the top. Show UNKNOWN predicates and restrictions before optional implementation examples.
3. **A profile N/A is conditional.** Keep absence evidence and reactivation triggers beside the decision. Credential protection is not N/A merely because secret material is successfully kept out of the worker.
4. **Read properties before records.** The human catalog is the normal control reading surface. Assessment records should show property, scope, result, material gap and next restricted transition first; machine IDs remain available for traceability.
5. **Separate baseline, strengthening and fault survival.** L1 is a complete boundary. L2 changes exposure/enforcement. L3 names an additional compromised function and surviving root. Avoid basic/better/best headings.
6. **Explain “claim” once.** A claim asserts that a security property holds for a defined scope under stated assumptions. Use “security property” for ordinary decisions; retain claim in assurance records.
7. **Explain EEB before listing nodes.** Everything that must remain constrained for an agent-caused action to remain contained. The frozen normative definition and downstream/persistent effects govern its actual extent.
8. **Make dependency decisions visible.** A list of selected joins is a reading aid, not a complete applicability decision. Assessment tooling must distinguish activated, demonstrably inactive and unknown conditions.
9. **Do not hide semantic limits.** Bounded tests and independent review cannot certify all harmful behavior absent. Describe the exact material predicate and residual risk next to its outcome.
10. **Separate three burdens.** Implementation effort, security importance and evidence strength are different. A costly mandatory boundary calls for narrower permitted reach when unaffordable.

These are presentation recommendations for a later framework draft. No website, interface implementation or normative simplification is included in Wave 3.
