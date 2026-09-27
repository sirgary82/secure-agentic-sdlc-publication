# Wave 2 drafting plan after architecture adoption

**Status:** future work only. The [architecture decision](ARCHITECTURE-DECISION.md) recommends readiness for human freeze review. Starting this plan requires **separate human adoption of the architecture and explicit Wave 2 authorization**. Neither readiness nor the existence of this plan starts drafting, assigns live-system permissions or adopts a control. Canonical files and prior research remain unchanged during Wave 1.5.

## 1. Draft from the frozen decisions and existing inventory

Use the adopted versions of the [seven candidates](README.md#human-review-candidates), A–F and the empty [schema proposal](control-schema-fragment.yaml). Preserve the [Wave 1 synthesis](../wave1/SYNTHESIS.md)'s **sixteen W1-C families and fifty original-candidate mappings** as the starting inventory. Research-family identifiers are traceability labels, not approved catalog IDs. Split future records only where distinct properties or accountable decisions need separate assessment; retain every source-to-family relationship and explain merges or exclusions.

Carry forward the seven reconciliation invariants and twelve F2 cases. Use them to challenge drafting coverage, not to create duplicate catalogs. Do not reopen taxonomy because a new tool or model name appears. A specific unowned material decision or incompatible rule warrants a targeted architecture review; useful implementation examples alone do not.

## 2. Establish the shared record before family drafting

First define the practical authoring template and reviewer checklist for C01/16's single joined assessment record. The workflow owner accounts for scope, topology and handoffs; independent substantive policy owners retain their decisions, and D7 owns acceptance/evidence sufficiency. Record one accountable owner per distinct claim, supporting implementers, authoritative inputs, required witnesses and receiving owners.

Confirm the shared vocabulary before dependent drafts: grant/typed authority graph; effective-capability descriptor; execution-path scope versus external limits; material predicates; requested/authorized/actual effect; loaded identity; aggregate budgets; revocation versus termination; and exact invariants versus bounded semantic findings. Protect the distinction between component admission, constrained staging/loading observations and workflow acceptance that gates activation or material changes.

## 3. Draft in dependency order

| Sequence | Existing families | Accountable drafting responsibilities and dependencies |
|---|---|---|
| 1 | C01/16: scope, policy and assurance record | Workflow/policy/risk owners with D7; establish ownership, protected changes, claims and evidence joins before technical records. |
| 2 | C02/03/04: identities, authority and aggregate effects | D2 identity/authorization and named resource/sponsor budget owners; D4 drafts accounting/lineage interfaces and D8 cessation evidence. Depends on scope and losses. |
| 3 | C06/07: context/data and communication | D1 defines observation/release/declassification policy; D5 owns actual routes/recipients; D2/D4 supply grant and state interfaces. Include provider exposure at A0. |
| 4 | C08/09/10: consumers, retained state and material admission | D4 owns confinement/state/loading and D6 admission. Depend on grants, data and route contracts; include discovery, scanner management and delayed privileged consumers. |
| 5 | C11: build/transfer lineage | D6 with D4 observations and D7 consumer expectations. Cover compiled, interpreted and configuration delivery without requiring nonexistent build steps. |
| 6 | C05/12/13: source, verification and consequential acceptance | D7 owns separate acceptance decisions, consuming D2 authority, D4 custody, D6 identities and D8 witnesses. Include assembled-workflow acceptance in the shared C01/16 context. |
| 7 | C14/15: evidence and response/recovery | Separate D8 evidence and response owners consolidate interfaces drafted throughout; D2/D4/D5/D6 retain actual response effects. Validate unknown outcomes and restoration. |
| 8 | C16 integration | D7 and workflow/risk owner assess composition, residual losses and invalidating changes across the complete candidate set. |

Evidence and recovery contracts begin with each dependency; sequence 7 reconciles them rather than postponing their design. Families crossing domains keep distinct decision owners and explicit handoffs. An optional orchestration view draws from this same record and creates no optionality in grants, budgets, state or revocation.

## 4. Apply one property/enforcer/evidence pattern

For each future record, connect named threat/loss to a scoped property, adversary and trusted base; identify external enforcement and authoritative inputs; then specify evidence producer/consumer, observation origin, coverage, procedure, acceptance criteria, binding, freshness and missing-evidence behavior. Distinguish preventive boundaries, detective support and governance. Record failure/recovery, exceptions and changes that invalidate evidence.

Use one authoritative applicability condition based on enabled capability, data, consequences, prerequisites and routes. L1 includes all relied-on protection and evidence. L2 inherits L1 with material exposure/enforcement improvements; L3 inherits L2 with a named stronger compromise/failure argument and justified evidence. Preserve the same scoped claim and explain protection versus evidence differences. Lifecycle tags cannot waive requirements; a maximum A label neither grants lower operations nor implies production.

References identify registered source, version/locator, relationship and limitations. Distinguish inherited practices, implementation examples, threat evidence and framework recommendations. Reuse the [related-work mapping](../../../mappings/related-work.md); withhold exact compliance/status claims dependent on unresolved Q7 material. No numeric standards-level equivalence or unsupported vendor effectiveness claim is permitted.

## 5. Specify tests and evidence without inventing results

Every relied-on boundary needs permitted, adversarial, tamper and outage procedures with observable acceptance criteria. Use synthetic data/credentials and bounded owned fixtures when implementation testing is separately authorized. Observe receivers and actual loaded configuration outside the declared compromise; a silent transcript is insufficient. Required evidence objects describe future procedures and rules, not completed results.

Carry forward targeted cases for background discovery, nested policy overrides, scanner privilege, transitive recipients, loaded substitution, creator-controlled material evidence, privileged cache imports and exact approval/use binding. Budget tests cover concurrent descendants, independent roots, repeated roots, uncertain outcomes, refunds, fences and idempotency. Revocation tests cover queues, tokens, leases, partitions, restore and irreversible effects. Separate-root accounting and aggregate private-read/public-write history cannot be replaced by task counters.

Use [F's model](validation/composition_model.py) as a regression aid for encoded semantics, with its assumptions explicit. Product claims require actual product evidence; existing synthetic checks and manual traces do not supply it. Unavailable evidence restricts the supported pattern or withholds the claim. No universal latency, reviewer count or semantic correctness threshold is invented.

## 6. Review and exit gates

Run structural validation, then semantic review: unique IDs, resolved predicate/evidence references, authentic external references, meaningful owner separation, complete route coverage, correct applicability and cumulative levels. Shape validity alone cannot close those gates.

An adversarial reviewer challenges the five F traces, all twelve F2 cases, trusted-base failures and harmful semantics despite valid integrity. An editorial reviewer checks traceability of all fifty original candidates, consistent terms, clear ownership, qualified sources and absence of duplicate or product-specific requirements. Record defects, rejected claims and residuals, and rerun affected checks after corrections.

Wave 2 exits with a human-review candidate catalog only when the sixteen-family inventory is dispositioned, every material handoff has an owner/enforcer/witness, all applicable baseline prerequisites are explicit, required tests/evidence are assessable, unresolved claims are narrowed or withheld, and adversarial/editorial findings are resolved. Human review separately decides adoption and any deployment validation. This plan does not start Wave 2 automatically.
