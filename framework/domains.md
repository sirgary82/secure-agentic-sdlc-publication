# Security domains — Architecture v0.1

**Status:** Architecture v0.1 — FROZEN. These are the adopted canonical domains. The historical [architecture decision](../research/notes/wave1.5/ARCHITECTURE-DECISION.md) and [E comparison](../research/notes/wave1.5/E-taxonomy-bakeoff.md) explain their approved origin.

## Seven domains, one owner per distinct decision

| ID | Domain | Definition and accountable decisions |
|---|---|---|
| D1 | Code & Data | Classification, permitted observation/context assembly, provider exposure, retention, trust, release and declassification. Include derived outputs, logs, names and metadata. |
| D2 | Identity, Authorization & Delegation | Human/workload/session identity, credential custody, grants, actual operation/target authority, delegation/combination conditions, budget policy and revocation. Named resource/sponsor owners set shared loss-relevant scopes and limits. |
| D4 | Execution Environment | Desired execution configuration and declared-versus-observed topology/capability; actual loading, dispatch, consumer confinement, queues, state imports, scheduling and accounting implementation. |
| D5 | Network & Communications | Direct and transitive ingress/egress, service relays, actual resource/recipient enforcement and evidence-output routes, applying D1 policy and D2 authority. |
| D6 | Software & Agentic Supply Chain | Component/material admission for a stated role; source/build/transfer lineage; actual model/configuration, tool, skill, plugin, hook and dependency identity; change/revocation revalidation. |
| D7 | Verification & Assurance | Material criteria, predicate-specific independence, evidence sufficiency and scoped assurance. Distinct acceptance decisions cover assembled workflows, source/artifacts and consequential effects. |
| D8 | Evidence, Response & Recovery | Separate evidence-policy/observation and response/recovery roles. Preserve trustworthy requested/authorized/actual observations; coordinate cessation, closure, quarantine and trusted restoration. |

Every distinct decision has one accountable owner, with named implementers and evidence producers/consumers. A mandatory workflow owner maintains the joined scope, route and handoff record. Sharing a team is possible where predicate-specific independence permits it; naming a second agent does not establish separation.

## Required interfaces

D6 admits a component, D4 establishes its actual loaded state and constrained execution, and D7 accepts the assembled workflow. These are three decisions; none substitutes for another. D7's assembled-workflow acceptance remains distinct from approving that workflow's eventual artifact or effect.

These dependencies do not authorize execution before acceptance. Staging, inspection and installation are themselves constrained. D7 composition acceptance gates activation/material changes; D4 keeps actual loaded state within accepted expectations through use and holds the dependent transition on mismatch or missing required evidence.

D2 budget policy names resource/sponsor limits across descendants and separate roots. D4 reserves and accounts for use; D8 supplies observed outcomes and cessation evidence. D1 governs data release; D2 grants operations; D5 constrains routes and actual recipients. D8 response coordinates D2 revocation, D4 job/state containment, D5 route blocking and D6 material quarantine. Coordination does not perform those effects by itself.

Each substantive policy owner approves its own values. D4's desired configuration and actual loading must preserve them. D6 provenance supports identity; D8 observations support actual effects; D7 decides evidence sufficiency. Integrity evidence alone cannot establish safe semantics.

## Disposition of original IDs

| Original ID | Disposition and reason |
|---|---|
| D1 | Keep; clarify data, derived-output, provider and evidence flows. |
| D2 | Keep and rename; make identity, custody, authority and delegation subdecisions explicit. |
| D3 | Retired/reserved peer ID; distribute all duties as below. Preserve ID in historical mappings; do not renumber D4–D8. |
| D4 | Keep and expand; actual consumers, topology, loaded state, dispatch and accounting need a visible execution owner. |
| D5 | Keep; clarify transitive routes and actual recipients. |
| D6 | Keep; absorb D3 material admission and distinguish it from loaded-state/effect evidence. |
| D7 | Keep; explicitly own assembled-workflow acceptance alongside separate source/artifact/effect decisions. |
| D8 | Keep and rename; separate evidence and response/recovery roles and tests. |

Former D3 duties move to D1 data/context; D2 grants/delegation/budget policy; D4 routing, configuration, capability declaration, execution and accounting; D5 routes; D6 model/tool/instruction/component admission; D7 workflow acceptance; and D8 evidence/cessation/recovery. The [full rationale](../research/notes/wave1.5/E-taxonomy-bakeoff.md#4-preserve-ids-and-make-every-removal-explicit) preserves the comparison against an amended eight-domain alternative.

The optional orchestration view renders the same mandatory workflow record. It creates no peer domain, parallel catalog or exemption when unused. Domain presence checklists cannot establish safe composition.
