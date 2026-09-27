# E — Assign decisions before choosing domains

**RECOMMENDATION: retain seven technical peer domains, with original IDs D1, D2, D4, D5, D6, D7 and D8.** The strongest amended eight-domain alternative also covers this comparison's inventory: D3 owns a precise workflow-composition admission decision, rather than an “AI stuff” category. Seven gives that decision an existing home in D7 and keeps observed execution topology with D4. Neither arrangement eliminates the need for a named workflow owner or evidence across domain interfaces. Seven is preferred because it avoids splitting the same acceptance, configuration and capability practices by component type; it has no identified orphan in the bounded inventory below. This is a **manual architecture comparison**, not an assessor-usability experiment, implementation validation or proof of universal completeness.

**Status:** proposed freeze decision, no canonical edits. **Evidence cutoff:** 2026-09-26 UTC. Inputs are the current constitution/core, Wave 1 synthesis, reconciliation, F2, open questions, registered evidence and final packages [A](A-authority-model.md), [B](B-acceptance-independence.md) and [C](C-effective-execution-boundary.md). All ownership assignments, counts and verdicts are architectural recommendations/inferences. Source facts are separately attributed. D's three profile matrices are checked below; its schema must preserve the ownership interfaces identified here. Original research disagreement remains preserved.

## 1. Both contenders must own the same decisions

The comparison fixes six components and twelve responsibilities before choosing labels. A component can perform several roles; an MCP server is not exempt from ordinary workload controls, and a security reviewer can be an untrusted execution consumer. Each distinct decision has one accountable role. Implementers and evidence producers can be different roles, and several roles can share a team where the required independence permits it. The named **workflow owner** is accountable for the completeness of the system inventory, joins, exceptions and reassessment in the C01/16 assessment record. That accountability is mandatory in both contenders; it is neither another technical domain nor permission to override data, grant or acceptance owners.

**Seven, S7:** D1 Code & Data; D2 Identity, Authorization & Delegation; D4 Execution Environment; D5 Network & Communications; D6 Software & Agentic Supply Chain; D7 Verification & Assurance; D8 Evidence, Response & Recovery. D7 owns workflow-composition acceptance using D4's observed topology and D6's admitted material. This is a specific material acceptance decision, separate from an artifact's eventual release acceptance.

**Eight, S8:** the same seven plus D3 **Agent and Workflow Composition**. Its exclusive property inside S8 is: **a workflow can be activated or materially changed only when its actual registered nodes, routes, roles, delegation shape and required acceptance transitions satisfy an independently approved composition contract.** D3 owns that admission decision and its composition criteria; it cannot waive D2 grants, D1 flows, D4 isolation, D6 component admission or D7 material evidence. D4 implements the admission result at activation and monitors actual loading. D7 owns assurance methods and evidence-sufficiency requirements; it does not duplicate D3's workflow admission decision. D3 also owns the intended capability/route manifest, which D4 must independently reconcile with actual execution.

This is a defensible S8, including for conventional queues and mixed human/agent workflows. It avoids the weakest version of D3, which merely collects model brands, tools, prompts and plugins. Its strength is a visible home for composition engineering. Its cost is a separate owner and transfer for decisions that S7 expresses through existing configuration and acceptance interfaces. D3 need not own a special component store: D6 already admits executable instructions, models/configuration, tools and dependencies. Assigning D3 parallel component-origin or supply-chain review would introduce duplication without improving the stated composition property.

**Evidence basis, not a domain-count mandate.** NIST treats aggregate trustworthiness and protected mechanisms explicitly; component assertions do not establish the system claim. SSDF already covers development responsibilities, toolchains and evidence. These justify system-level decisions in both designs, without choosing seven or eight headings. ([E-S01/F-S03, SP 800-160v1r1, Appendices D–F](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-160v1r1.pdf); [D-S01/F-S05, SSDF 1.1](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-218.pdf)). RFC 8693 supplies delegation vocabulary but no automatic transitive authorization/revocation guarantee; a D3 heading would not supply that mechanism. ([E-S10/F-S09 §§2.1, 4.1](https://www.rfc-editor.org/rfc/rfc8693.html)).

### Distinct decisions resolve apparently shared ownership

The following allocation applies to **every cell** in the six-component inventory. A row containing several decisions names them separately; it never assigns a single decision to two domains. The table is the owner key for both taxonomies, so the component tables need not repeat domain numbers 72 times.

| Responsibility | Distinct accountable decision in S7 | Same decision in S8 |
|---|---|---|
| Identity | D2 identity issuer: authenticate human, workload and session bindings; credential custody | Same |
| Authorization | D2: grant/operation/target/delegation and combination permission. D1: data observation, release and declassification policy. D2 resource/sponsor budget-policy owner: loss-relevant scopes/limits | Same; D3 cannot create rights or waive budgets |
| Capability declaration | D4 platform owner: reconcile declared interfaces, triggers and reachable effects with actual topology; workflow owner ensures completeness | D3 composition owner: own manifest and reconciled declaration, consuming D4's observed topology |
| Admission | D6: component identity and suitability for declared role. D7: assembled workflow-composition acceptance | D6 retains component admission. D3 exclusively decides workflow-composition acceptance |
| Configuration | D4: desired executable routing/configuration. D6: accepted component/configuration identities. D4 loader: actual materialized/loaded state. Each substantive policy owner approves its own policy values | D3 owns desired composition/routing configuration; other decisions unchanged |
| Execution | D4: containment, dispatch, scheduling, persistent-state import, accounting implementation and actual custody | Same; D3's activation result is an input, never a sandbox |
| Network | D5: enforce transport, service/recipient and relay restrictions using D1 release policy and D2 grants | Same |
| Provenance | D6: authentic component/source/build/transfer lineage. D8 evidence owner: authentic decision/effect observations. D7: acceptance of evidence for each material predicate | Same; composition-admission outcomes are produced by D3, preserved by D8 |
| Verification | D7: material criteria, predicate-specific independence, evidence sufficiency and artifact/effect acceptance. D4: constrained verifier execution | Same, except D3 owns the already-separated workflow-composition decision |
| Telemetry | D8 evidence owner: required event/coverage/retention policy and protected evidence joins; each enforcer produces its own observations | Same |
| Response | D8 response owner: coordinate cessation, establish closure and govern recovery. D2 revokes grants; D4 stops jobs/state reuse; D5 blocks routes; D6 quarantines components—separate effect decisions | Same; D3 withdraws composition admission when affected |
| Lifecycle/change | Each substantive owner: approve changes to its policy; D7: reassess dependent acceptance/assurance claims; workflow owner: track affected joins and exceptions | Same, with composition changes and withdrawal owned by D3 |

Configuration is deliberately decomposed: accepting a package digest does not approve its permission settings, and approving settings does not prove they loaded. Provenance is likewise decomposed: D6's correct artifact lineage cannot establish D8's observed deployment effect or D7's semantic judgment. Those are necessary interfaces in both contenders, not ambiguous ownership or duplicate controls. Resource-budget policy has an explicit **D2** home under C04: the named resource/sponsor owner approves loss-relevant scope and limits, and the authorization owner ensures grants respect them. D4 implements accounting, capacity scheduling and counters; D8 observes outcomes. Calling the budget owner D3 would not remove any of those decisions.

## 2. Six identical components expose the ownership joins

The inventory contains **72 responsibility cells**: six components × twelve responsibilities. Each cell below inherits the explicit S7/S8 owner key above, including decomposed configuration, provenance and response decisions. It describes a concrete object or question, not an observed product capability. Both alternatives assess the identical implementation and losses; S8 cannot make the example safer simply by adding a D3 approval record.

| Responsibility | C1 Coding agent | C2 MCP server | C3 Skill/plugin |
|---|---|---|---|
| Identity | Sponsor, writer workload, session | Caller, server workload, backend identity | Publisher, loader and executing workload |
| Authorization | Private reads, draft writes, PR/CI operations | Tool operation, backend resource, caller delegation | No rights from instructions; explicit execution grant |
| Capability declaration | Reads, shell, Git helpers, PR/CI triggers | Local execution, nested calls, service relays | Instructions, install hooks, transitive fetches |
| Admission | Model/harness/tool versions and workflow role | Adapter/server state and registered service role | Identified code/instructions/dependencies and intended role |
| Configuration | Desired routes, accepted hooks, actual loaded policy | Registry/schema settings, policy custody, loaded adapter | Resolved reference, accepted settings, actual loaded bytes |
| Execution | Workspace, helpers, subprocesses, task cache | Adapter process, backend workers, queue consumers | Install/activation sandbox and later consumers |
| Network | Provider, repository, registry and telemetry recipients | Same-host wrong tenant; onward external fetch | Install network and output/metadata recipients |
| Provenance | Accepted source → observed tests → PR receipt | Requested tool → backend decision → actual receipt | Requested ref → resolution → materialization → loading |
| Verification | Protected tests and independent source acceptance | Validate operation, target and delegated scope | Role-specific review; identity is not safe behavior |
| Telemetry | Sensitive reads, changes, grants and effects | Caller/backend joins and missing outcomes | Installation, loading, version drift and activation |
| Response | Revoke writer; stop children; quarantine task state | Invalidate sessions/queues; confirm backend rejection | Withdraw component; stop consumers; handle persisted state |
| Lifecycle/change | New tools/routes invalidate reach assumptions | Schema/backend/endpoint change triggers reassessment | Update/auto-update/cache replacement requires revalidation |

| Responsibility | C4 AI security reviewer | C5 Deployment agent | C6 Delegated workflow |
|---|---|---|---|
| Identity | Reviewer workload distinct from creator authority | Releaser, signer, production service identities | Sponsor, root, child and queue identities |
| Authorization | Read actual artifacts; report; bounded veto role | Exact artifact/target/action, no self-granted exception | Root/child grants, independent additions and shared budgets |
| Capability declaration | Parsers, dynamic samples, report writes, management paths | Sign, publish, deploy, rollback and migrations | Fan-out, depth, indirect/delayed reach and state |
| Admission | Reviewer model, scanner and test configuration | Release components, workflow and receiving role | Nodes admitted individually; composition accepted separately |
| Configuration | Protected criteria; loaded runner/model settings | Protected gates, actual release config and target state | Desired graph, current edge policy and loaded dispatch |
| Execution | Sample compartment excludes management authority | Custody through irreversible effect; constrained migrator | Reservations, queues, concurrent workers and partition leases |
| Network | Sample isolation, findings and evidence recipients | Approved production endpoints and service dependencies | Child relays, shared-service metadata and cross-task paths |
| Provenance | Actual tested subject and independent observations | Source/output/signing lineage plus deployment receipt | Immutable derivation, decisions, reservations and effects |
| Verification | Independence per material predicate, shared failures | Current acceptance and compare-and-act preconditions | Graph consistency, creator separation, aggregate constraints |
| Telemetry | Findings including failure/skip/unknown, observer origin | Requested/approved/actual object and target | Cross-root counters, duplicates, gaps and last accepted effects |
| Response | Revoke compromised reviewer; invalidate dependent checks | Stop new rollout; safe existing service; separate recovery | Revoke lineage; fence queues; reconcile leases and tokens |
| Lifecycle/change | Model/criteria/provider changes invalidate specific evidence | Target/policy/artifact drift requires renewed acceptance | Reparenting/regrant/restore retains history and reassessment |

The skill/plugin row has no fictional persistent “agent identity”: publisher, installer, loader and actual workload identities suffice. The reviewer row receives the same execution, credential and network treatment as the coding agent. Hosted service internals that cannot be observed remain explicit trust dependencies or restrict the claim. These points prevent object labels from silently changing the security standard.

**Manual inventory result:** all 72 cells resolve to the owner key in both designs; zero cells remain without an accountable decision owner. This count is coverage of this fixed inventory, not 72 controls or proof that every future property is covered. No cell requires parallel approval of the same decision: the configuration/provenance decompositions concern different facts. S8 transfers three decision classes to D3—capability declaration, desired composition configuration and composition admission—and adds their interfaces to D4/D7/D6; S7 retains these interfaces inside existing domains while still requiring distinct roles where independence matters. The number of real enforcement points does not fall when a heading is removed.

### The same failures reach the same decisions

These are **manual traces**. “Reject” means required by the proposed architecture, not measured rejection. For each row the allowed control holds all boundaries effective and supplies the required evidence; an absent effect alone is not proof of containment.

| Same worked case in S7 and S8 | S7 accountable decisions and handoff | S8 difference and verdict |
|---|---|---|
| C1 local writer opens PR → isolated CI; later production needs new grant | D4 declares A3 PR plus A2 CI reach; D2 grants PR/test scope; D7 accepts composition and later release separately | D3 owns declaration/composition admission. Both permit PR/test, deny production without new authority; neither equates A3 with production only |
| C2 MCP → internal helper → unauthorized tenant/external sink | D2 checks actual operation/recipient; D1 forbids release; D5 enforces relay; D4 contains server; D7 refuses unsupported composition | D3 refuses composition. Both reject forbidden receiver, permit authorized receiver on the same route; a host allowlist is insufficient |
| C3 accepted plugin reference resolves/loads different state and changes a gate | D6 rejects mismatched material; D4 loader binds actual bytes; protected substantive policy owner refuses gate change; D7 invalidates affected acceptance | D3 additionally withdraws composition admission. Both reject loaded substitution; permit accepted identified plugin under unchanged constrained authority |
| C4 independent reviewer runs hostile sample with management credential | D4 separates sample/management; D2 denies management use; D7 requires an independent observation for each material finding | D3 must not accept this privileged composition. Both reject management access even for admitted samples; permit isolated analysis and bound findings |
| C5 correct signature, changed target or fabricated test witness | D7 rejects missing/mismatched material evidence; D2 checks current target grant; D4/resource preserves checked-state custody; D8 observes effect | D3 does not replace any of these decisions. Both reject mismatch; permit actual accepted artifact at current authorized target; harmful missed semantics remain residual |
| C6 A→B→C plus independent roots, private reads/public writes, queued revocation | D2 attenuation/combination; D1 conservative output policy; D2 resource/sponsor owner shared limits; D4 atomic reservations/fencing; D7 separation; D8 cessation evidence | D3 checks graph contract but grants no extra rights. Both reject budget reset, descendant “independent” approval and prohibited release; permit bounded jobs/new independent recovery after reassessment |

The facts motivating these cases remain qualified. Invariant's private/public demonstration is not a universal MCP defect; Strands' nested consent fix does not prove all operator configuration protected; Plugin4Shell patch claims remain researcher-attributed. Anthropic's scanner bridge occurred in reduced-safeguard evaluations, with a subsequently revised belief interpretation. None supplies evidence that one taxonomy outperforms the other. ([C-S10](https://invariantlabs.ai/blog/mcp-github-vulnerability), [RI-S08](https://aws.amazon.com/security/security-bulletins/2026-089-aws/), [RI-S10](https://www.air.security/blog-posts/plugin4shell), [RI-S01](https://www.anthropic.com/news/investigating-incidents-cybersecurity-evals), [RI-S02](https://www.anthropic.com/research/alignment-assessment-cybersecurity-incidents)).

**Small and distributed forms:** a simple offline worker with protected promotion uses the same owner key. Its composition is a short worker→artifact→acceptance graph; absent network/delegation paths need evidence. A distributed workflow adds MCP, relays, queues, state and independently granted roots, but no new decision category in this comparison. S8's D3 is useful navigation for the latter; it must also assign the simple case without inventing an orchestration service. S7's optional orchestration view can render the larger graph, but every underlying obligation applies when that view is omitted.

## 3. Seven wins on reuse, not missing obligations

The following judgments address the **ten requested criteria**. “Equal” means no structural advantage identified in this manual comparison, not experimentally equivalent usability or security. No votes, source counts or vendor-feature inventory determine the result.

| Criterion | S7 versus strongest S8 | Decision and condition |
|---|---|---|
| Clear ownership | Both resolve each distinct decision; S8 makes composition ownership conspicuous, S7 gives D7 a specific composition predicate set | Equal coverage; retain explicit D7 composition owner in S7 |
| Minimal duplication | S7 reuses one acceptance/configuration framework. S8 avoids literal duplicates only by separating composition admission from ordinary acceptance and defining their interface | S7 preferred; do not write a second orchestration control catalog |
| Absence of orphan controls | Both map 72 cells and the family/invariant/F2 inventory below | Equal within inventory; seven has no identified material AI/agent/tool orphan |
| Comprehensibility | S7 explains stable security decisions; S8 gives distributed workflows a discoverable entry point but can suggest other domains exclude agents | S7 with optional orchestration navigation; actual reader comprehension unmeasured |
| Assessor usability | S8 offers one composition checkpoint. S7 needs a visible workflow record with references to accountable owners | No empirical winner; require the same join record in both, not domain-presence checkboxes |
| Vendor neutrality | Both describe grants, effects, admitted state and evidence without mandating a product | Equal; model/MCP branding confers no special authority |
| Resistance to future model/tool changes | S7 classifies new objects by effects and ownership. S8 must decide which changed routing/behavior belongs to D3 versus conventional configuration | Modest S7 advantage; both require changed loaded state and assumptions to invalidate evidence |
| Ability to express cross-cutting properties | Both need typed authority/data/state edges and predicate-to-observer links | Equal; a D3 peer does not own every cross-domain relationship |
| Ability to handle delegation/orchestration | Both apply A's derivation, history, shared budgets, queues and revocation contracts. S8 foregrounds orchestration | Equal protection; optional S7 view is useful, underlying obligations mandatory |
| Risk of an “AI stuff” dumping ground | S8's precise composition property limits this risk but needs continuing editorial discipline. S7 distributes component objects by decision | S7 preferred; D6 must still assess AI instructions/configuration concretely rather than hide them in generic dependency prose |

The gain is modest and architectural: **fewer topic-specific ownership partitions with equal bounded coverage**. Seven is not intrinsically safer, and eight is not rejected as incoherent. If later drafting cannot keep workflow composition visible and accountable in D7/C01, that is a defect requiring correction; the present inventory does not establish a need for a unique eighth security property. Conversely, restoring the original broad D3 title would undo the disciplined S8 comparison and recreate competing admission, configuration and tool-control chapters.

### Existing families and challenges stay owned

The sixteen-family mapping preserves separate decision owners even when a family spans them. `Cnn` refers to research family W1-Cnn, not adopted catalog IDs. Under S8 only the explicitly noted composition/declaration portions move to D3; other assignments are identical.

| Inventory | S7 accountable decisions; S8 delta |
|---|---|
| C01, C16 | Named workflow/policy/risk owners maintain scope and protected change accountability; D7 accepts scoped assurance. S8 transfers composition-admission decision to D3, not residual-risk ownership |
| C02, C03 | D2 identity, custody, grants and effect authorization; D1 supplies release policy; D5 enforces routes. No S8 transfer |
| C04 | D2 grant/delegation and resource/sponsor budget policy; D4 lineage/reservations/accounting; D8 closure evidence. S8 D3 validates declared graph compatibility without duplicating these decisions |
| C05, C12, C13 | D7 source/policy/artifact/effect acceptance, material predicates and independence; D2 checks operation grants. S8 does not transfer these to D3 |
| C06, C07 | D1 context/data/release/declassification; D5 path/recipient enforcement. No S8 transfer |
| C08, C09 | D4 consumer containment, receiving privilege implementation and retained-state separation. No S8 transfer |
| C10, C11 | D6 component admission/loading identity and source/build/transfer lineage. S8 D3 separately accepts composition, never certifies admitted code harmless |
| C14, C15 | D8 evidence integrity/coverage and coordinated cessation/recovery as separately owned decisions; D2/D4/D5/D6 execute their specific response effects. S8 adds withdrawal of D3 composition admission |

All **seven reconciliation invariants** resolve: I1 policy custody to its substantive owner under C01; I2 operations/releases to D2 and D1 as distinct policy decisions; I3 execution/imported state to D4; I4 identified material to D6 and accepted use to D7; I5 predicate independence to D7; I6 budgets to D2, accounting to D4 and cessation to D8; I7 observed evidence to D8. These joins are mandatory, not multiple domains accepting the same predicate.

| F2 challenge | Concrete responsible decisions in both designs |
|---|---|
| X01 inactive policy; X02 nested consent | Substantive policy owner protects settings; D4 proves actual effective loading/dispatch; D2 denies caller-created authority |
| X03 background Git; X04 scanner bridge; X05 evaluator/helper relay | D4 contains every consumer; D2 withholds unjustified credentials; D5 controls actual recipients; D7 accepts composition in S7, D3 in S8 |
| X06 shared metadata | D1 governs visibility/trust; D4 enforces namespace/import separation; D8 observes and coordinates cleanup |
| X07 resolved/loaded substitution | D6 accepts identified state; D4 preserves actual loading/custody; D7 invalidates dependent acceptance |
| X08 uninspected DLP | D1 defines permitted release; D5 restricts uncovered routes; D7 withholds broader confidentiality claim |
| X09 reused presence/deputy | D2 separates authentication from current operation/delegation authorization; D7 binds approval |
| X10 false witness | D8 supplies surviving observations; D7 rejects creator-controlled material evidence despite authentic storage |
| X11 independent roots exhaust service | D2 resource/sponsor owner defines shared scope/limits; D4 enforces reservations across roots; D8 evidences actual use/cessation |
| X12 correct provenance misses harm | D7 requires relevant bounded semantic evidence; risk owner accepts disclosed residual losses; service owner supplies consequence/recovery limits |

These tables yield **zero unassigned decision classes and zero unresolved critical ownership handoffs within the enumerated families, invariants and cases**, for either amended contender. They do not count necessary cross-domain interfaces as duplication. Actual interface integrity remains a deployment obligation. F2's cases are constructed; METR's underlying executor observations are bounded behavioral evidence, and Microsoft's documented DLP exclusions describe coverage limits rather than a tenant test. ([F2](../wave1/F2-post-reconciliation-red-team.md), [RI-S13](https://metr.org/blog/2026-08-26-openai-hugging-face-incident-investigation/), [RP-S20](https://learn.microsoft.com/en-us/entra/global-secure-access/how-to-network-content-filtering)).

## 4. Preserve IDs and make every removal explicit

| Original domain | Final proposed action | Rationale and responsibility retained |
|---|---|---|
| D1 Code & Data | **KEEP; clarify** | Own observation, data classification, release/declassification and retention, including derived outputs, metadata, provider exposure and evidence |
| D2 Identity & Access | **KEEP; RENAME** Identity, Authorization & Delegation | Separate identity/custody, grant/target authority, delegated and combined history constraints, shared budget policy and revocation; named resource/sponsor subowners |
| D3 AI, Agents & Tools | **REMOVE peer; MERGE all duties** | Admission to D6; desired routing/capability declaration and loaded execution to D4; grants/budgets to D2; composition acceptance to D7; evidence/cessation to D8; data/routes to D1/D5; workflow owner accounts for joins |
| D4 Execution Environment | **KEEP; expand** | Runtime consumers, dispatch, scheduling, actual loading, compartments, shared state and accounting implementation; graph completeness does not establish enforcement |
| D5 Network & Communications | **KEEP; clarify** | Enforce direct/transitive routes and actual resource/recipient restrictions, including telemetry and service relays |
| D6 Software & Agentic Supply Chain | **KEEP; MERGE D3 admission** | Admit actual models/configuration, tools, skills, plugins, hooks and dependencies for stated roles; own source/build/transfer lineage and changed-material revalidation |
| D7 Verification & Assurance | **KEEP; clarify composition acceptance** | Own independently protected material criteria/evidence and distinct workflow, source, artifact and effect acceptance; origin/authority evidence does not prove safe semantics |
| D8 Runtime, Monitoring & Response | **KEEP; RENAME; SPLIT responsibilities** Evidence, Response & Recovery | Evidence owner and cessation/recovery owner have separate records/tests; preventive enforcement remains at D2/D4/D5/D6 |

**ADD required join fields to the shared C01/16 assessment record, not a new peer domain or parallel record.** Its workflow owner identifies every consequential edge, the authoritative inputs, one owner per decision, required enforcers, observer/consumer, failure state, invalidating change and next handoff. **ADD an optional orchestration view** for navigation over that same record. Removing the view cannot remove delegation, budget, state or revocation obligations. Preserve all eight constitutional principles and original domain IDs; D3's retired identifier remains in migration mappings.

The authority graph and C's execution-path graph are assessment representations. The effective execution boundary is the actual composed enforcement across those paths. The record must distinguish standing authorization from a genuinely new grant, trace conservative private-data output restrictions across the same compromise unit, retain creator relationships for separation, and carry independently observed loaded state. Neither moving a box to D3 nor signing the graph implements those conditions. Likewise, a review model's different name cannot replace B's predicate-specific independence. SLSA's authentic lineage/consumer expectations address narrower integrity claims, with no semantic-safety or domain-count guarantee. ([E-S03](https://slsa.dev/spec/v1.2/build-requirements), [D-S04/E-S04](https://slsa.dev/spec/v1.2/verifying-artifacts)).

## Conclusion

Seven is ready for the composed architecture challenge **provided the proposed schema retains workflow-composition acceptance in D7, shared budget policy in D2, observed execution/loading in D4, and the workflow owner's mandatory join record**. These are substantive outcomes of the comparison, not optional navigation details. D's three worked profiles were checked through their complete thirteen-dimension matrices: none requires a new D3 property, and none permits an essential boundary to become optional at L1.

Remaining uncertainty concerns reader navigation and deployment evidence, not an unidentified security owner in this inventory. Later usability work could favor a different presentation without changing the underlying authority model. Reopen the taxonomy only for a specific new unowned decision or a demonstrated critical handoff failure; do not grow the domain list merely because another AI component appears.
