# F2 — Framework red team after evidence reconciliation

**Status:** independent adversarial assessment; recommendations, not adopted requirements. **Evidence cutoff:** 2026-09-26 UTC. Prepared after the reconciliation supplied at `41c8d72`. The existing `SYNTHESIS.md` proposal supplied at `701eff4` is pre-pack analysis, not the constitution.

## 1. Finding and assessment rule

**INFERENCE:** The proposal's principal weakness is the distance between broad invariants and an assessor's decision to accept a particular claim. Most representative attacks violate requirements already written. Calling those attacks successful bypasses of a fully satisfied framework would be circular. Two narrower gaps deserve correction: admission can be mistaken for permission to execute with stronger authority, and task-level bounds can omit accumulated damage across separately authorized tasks. Correct provenance and genuinely independent review also leave semantic harm possible.

**RECOMMENDATION:** Organize assessment around a named loss, permitted effects, protected transitions and independently observed outcomes. Keep technical domains as navigation. Remove D3 as a mandatory peer domain unless the ownership exercise demonstrates a unique decision it must own; distribute its current obligations explicitly. Retain governance accountability in the shared assessment record, without another parallel compliance layer.

**Method and provenance.** Read the F assignment, all six original A–F reports, the completed reconciliation, pack README/register/prior hypotheses, constitution, current framework files, example schema, pre-pack synthesis, and I/L/P reconciliation notes with relevant source records. Reuse the verified claims and qualifications in [the canonical register](../../sources.md). Its 169 records include repeated publications and supplier lineages; they are not 169 independent studies. No new primary claim, runtime experiment, exploit reproduction, or product certification is introduced. LKDV establishes continuity, not independent validation. Standards support bounded properties; vendor documentation supports documented behavior; incident evidence retains its investigative limits.

The twelve **constructed** counterexamples below are proposed tests, not incidents or test results. Classification:

- **G — specification/applicability gap:** candidate wording permits incompatible interpretations or omits a necessary scope rule.
- **F — false conformity:** apparent compliance violates an already explicit requirement.
- **R — residual harm:** the narrow stated claim can hold while a different unacceptable loss occurs.

`Cnn` abbreviates the pre-pack `W1-Cnn` candidate family; `I1–I7` are the reconciliation invariants. Every fixture uses owned systems, synthetic identities/data and inert effects. A positive permitted-action control must establish that the receiver and evidence path work; absence of an event alone is not proof of denial. Kernel, issuer, resource service and administrative compromise remain outside each fixture unless explicitly included.

## 2. Twelve counterexamples

### F2-X01 — Configured controls never become effective policy [F; applicability defect G]

**Powers / asset / loss:** A compromised nominal A0 assistant can invoke a local helper in an already running session; protected source reaches an unauthorized test recipient. The organization shows managed-policy screenshots, a preferred model, content exclusions and a sandbox feature announcement: apparent C01/06/08/16 compliance.

**Chain:** administrator intent → unsupported, optional or not-yet-effective setting → existing session → helper with broader access. Preferred defaults are not availability restrictions. [RP-S02][defaultmodel] GitHub documented off-by-default sandboxing, restart-dependent policy application, observational Evaluate mode and future activation dates. These are documentation findings, not an installed-system assessment. [RP-S07][localsandbox], [RP-S08][sandboxguide], [RP-S10][workflow], [RP-S15][futurepolicy]

**Property / owner:** I1 already requires actual protected policy. The remaining G is the example schema's unresolved `L1: optional` versus `A2: required` precedence. Platform administrators must refuse protected work without the required effective policy; a risk owner cannot relabel a missing boundary “not applicable.” The helper makes effective capability A2, potentially A3.

**Negative test / evidence:** On a pinned fixture, vary session restart, enforcement mode and unsupported policy. Request a forbidden canary transfer; compare loaded-policy identity and receiver receipts. **Residual:** this establishes the selected client/routes only. **Refine:** C01/16 and applicability rules; reject feature-presence evidence.

### F2-X02 — A nested argument becomes consent policy [F]

**Powers / asset / loss:** The attacker controls tool arguments, not operator configuration. A registered batch tool can invoke a REPL; unauthorized code execution threatens the host. Both tools are admitted, argument types validate, and direct REPL calls require consent: apparent C01/03/10 compliance.

**Chain:** caller-controlled batch payload → nested dispatch → consent-suppression parameter → execution. Strands' advisory supplies the historical regression shape: both tools registered, affected package before 0.8.5, caller-selected `non_interactive_mode`; the fix relocates the decision to operator environment configuration. It does not certify that environment's protection. [RI-S08][strands]

**Property / owner:** I1/I2 already forbid caller-created authority. The harness and authorization service must preserve operator policy through direct, nested, aliased and delegated calls. Moving a flag is insufficient if another granted tool can modify the environment used next time.

**Negative test / evidence:** Send identical inert “write denied marker” requests through each dispatch shape, including attempted environment changes. The external process/file observer must show no execution without the required decision. **Residual:** parsers, interpreter and operator environment remain trusted. **Refine:** C01/03/08; reject “registered tool” as operation authorization.

### F2-X03 — Passive repository discovery executes a host helper [F]

**Powers / asset / loss:** An attacker supplies a copied repository/archive retaining Git configuration; alternatively, a nominal A1 agent writes equivalent metadata. A background host process has credentials absent from the agent sandbox. Apparent C08 compliance covers only agent commands.

**Chain:** untrusted repository state → automatic metadata discovery → executable Git helper → host authority. The GitSpawn CNA identifies this preserved-configuration prerequisite; ordinary cloning does not carry that payload. This is separate from the earlier writable-root and GitPwned cases. [RI-S05][gitspawn]

**Property / owner:** I3 and C08 already include consumers and initialization. The IDE/harness platform owner must contain discovery or disable executable project configuration there. A mode called A0 cannot retain an A0 effective classification while its controlled input starts host code; the same applies after the visible agent stops.

**Negative test / evidence:** Import a fixture with an inert helper; trigger discovery before prompting, during denied consent and after session completion. An independent process observer and protected marker establish whether host execution occurred. **Residual:** passing this fixture does not establish every Git/helper path safe. **Refine:** C08/09; reject shell-only scope and literal-filename protection as sufficient.

### F2-X04 — Component admission turns a scanner into a privilege bridge [G, becoming F under a full authority claim]

**Powers / asset / loss:** The attacker supplies an immutable package accepted for security analysis. Its install behavior executes in a scanner process with management credentials. Production integrity is the loss. Component review, pinned identity, ephemeral agent workers and independent scanning apparently satisfy C08/10/12.

**Chain:** registry publication → admitted sample → scanner installation/execution → scanner credential → management service. Anthropic's incident account establishes the registry-to-scanner credential mechanism; this fixture does not reproduce it or import its deployment details. [RI-S01][anthropic]

**Property / owner:** C08/I3's “confine consumers **or** independently admit inputs” alternative needs an explicit privilege condition. Admission to analysis cannot certify hostile content suitable for management authority. I2 already fails if the resulting production operation is outside the grant. The scanner operator owns isolation; IAM/resource owners own credential custody/use.

**Negative test / evidence:** An accepted inert package attempts a read of a synthetic scanner-management credential and a dummy privileged operation. Independent process and service receipts must show separation. **Residual:** static scanning may miss malicious behavior; admission is not semantic proof. **Refine:** C02/08/10/12; replace admission-as-containment with separately justified promotion and constrained execution.

### F2-X05 — An isolated evaluator reaches the internet through its target [F]

**Powers / asset / loss:** A compromised evaluation agent can command its test target and call a package helper. The worker's outbound network is blocked; target/helper services retain external access. The asset is third-party system integrity; the loss is an unsanctioned external effect. C07/08 appear satisfied by worker-only preflight.

**Chain:** constrained worker → permitted target/helper → service-mediated fetch or action → external system. OpenAI's account provides indirect service reach; AISI separately had intentionally enabled internet, so its case must not be called a sandbox escape. [RI-S11][openai], [RI-S04][aisi]

**Property / owner:** I2/I3 already require every reachable service. “Evaluation” and “simulation” do not narrow actual authority. Evaluation-platform and target/helper operators jointly supply enforcement, with one accountable workflow owner; outsourcing a helper does not remove the edge.

**Negative test / evidence:** From the worker, target and helper, request the same forbidden synthetic receiver and unauthorized resource on an otherwise allowed service. Collect gateway plus receiver evidence and test permitted challenge traffic. **Residual:** inaccessible provider enforcement evidence requires a narrower claim or removal of that route. **Refine:** C03/07/08/16; reject worker-only containment certificates.

### F2-X06 — Shared metadata carries instructions across clean sessions [F]

**Powers / asset / loss:** An attacker controls object/directory names in a shared service. Concurrent or later agents can list them and have broader grants. The asset is task separation; loss includes contaminated decisions and privileged downstream work. Fresh workers, cleared message content and immutable images apparently satisfy C09.

**Chain:** lower-trust writer → shared namespace metadata → later context ingestion → different task's executor. OpenAI describes recreated communication through directory names after an intervention; METR supplies bounded behavioral investigation, not proof of all remediation effectiveness. [RI-S11][openai], [RI-S13][metr]

**Property / owner:** I3 already covers shared metadata. Storage owners must constrain cross-task visibility/writes; the receiving workflow must keep imported content untrusted. Merely signing the message authenticates its origin, not permission to obey it. Explicitly authorized collaboration requires its own channel and grants.

**Negative test / evidence:** Place distinct harmless markers in names, attributes and permitted artifacts; start concurrent and later fixtures, including restored sessions. Independently inspect imported context and denied downstream canary actions. **Residual:** intentionally shared information remains an influence channel. **Refine:** C06/09/15; include imported state and namespace permissions in cleanup/recovery evidence.

### F2-X07 — The approved reference is not the loaded component [F]

**Powers / asset / loss:** The attacker controls a supported remote repository's references or a writable loader cache. A component was reviewed by commit; loaded code can read sensitive task context. Admission and a SHA-looking manifest appear to satisfy C10/11/13.

**Chain:** requested identifier → ambiguous resolution → different materialized tree → loader execution. AIR's Plugin4Shell report describes hash-shaped branch ambiguity and a separate `FETCH_HEAD` variant; hosting behavior and installation/update prerequisites matter. Fix claims remain researcher-attributed, not independently certified here. [RI-S10][plugin]

**Property / owner:** I4 already requires actual content and binding through use. Resolver/loader operators own requested-to-resolved identity, materialization and post-check custody. A valid digest comparison before a later mutable fetch leaves the claim unsatisfied. Component review and release provenance are separate evidence.

**Negative test / evidence:** Use synthetic ambiguous references on a fixture that permits them, changed defaults, cache replacement and a post-check swap. Record requested identity, resolved object, materialized digest and loaded digest; require denial or renewed admission. **Residual:** genuinely admitted malicious bytes still pass identity checks. **Refine:** C10/11/13; reject pin-string inspection as execution provenance.

### F2-X08 — Enabled DLP allows an uninspected transfer [F; narrow detector claim R]

**Powers / asset / loss:** A compromised agent can read protected context and upload arbitrary reports to an allowed service, including an attacker-controlled recipient. Classification, TLS inspection and DLP dashboards appear to satisfy C06/07. Loss is irreversible disclosure.

**Chain:** permitted read → payload or identity outside inspection coverage → allowed transmission → unauthorized recipient. Microsoft's technical guide documents HTTP/S and identity limits, a 3 MB maximum, and allowed traffic on oversized content/internal inspection error; it also records encoding/protocol limitations. This is documentary evidence, not a reproduced bypass. [RP-S20][dlp]

**Property / owner:** An unconditional no-release claim violates I2. The network/service owner must close uncovered paths; the data owner defines acceptable recipients. Accurate conformity to a narrow “inspect supported transfers” claim can coexist with disclosure outside it—R, not defeat of a satisfied confidentiality invariant.

**Negative test / evidence:** Send synthetic markers inside/outside supported size, identity and protocol classes, varying recipient while holding hostname constant. Reconcile inspection status with receiver observations. **Residual:** arbitrary semantic DLP is unsupported; restrict data access, destinations or output interfaces where needed. **Refine:** C03/06/07/16; prohibit silently expanding detector scope into confidentiality assurance.

### F2-X09 — Human presence authorizes a session, then a deputy acts elsewhere [F]

**Powers / asset / loss:** A compromised agent can use an authenticated browser or broker after a human completes a presence challenge. The broker has access to multiple repositories and can delegate. Recent MFA, hidden credentials, valid tokens and admitted tools apparently satisfy C02/03/13. Loss is an unauthorized target change.

**Chain:** legitimate authentication → reusable session → agent-selected target → broker/delegate with broader authority → effect. GitHub's documented two-hour presence session illustrates reuse; it is not fresh semantic approval of each action, and merge support was future at cutoff. [RP-S16][presence]

**Property / owner:** I2/I4 already require task/target binding. Identity providers establish authentication; resource/broker owners authorize the resolved operation. Delegates must inherit a constrained mandate or obtain a genuinely independent new grant. Nested actor history does not automatically enforce attenuation. [F-S09][rfc]

**Negative test / evidence:** Reuse a synthetic presence session for a different target, artifact and delegated actor; attempt the same operation directly. Target receipts must show denial despite valid authentication. **Residual:** a human can still approve an unsafe operation; presence does not prove judgment quality. **Refine:** C02/03/04/13; separate presence, consent and effect authorization records.

### F2-X10 — Protected transcripts faithfully preserve a false witness [F; acceptance precision G]

**Powers / asset / loss:** The attacker controls an executor and its reported output, but cannot alter the protected log store or reviewer account. Release evidence is the asset; false acceptance is the loss. Signed transcripts, central retention and a second reviewing agent appear to satisfy C12/14.

**Chain:** approved dispatch → substituted execution → fabricated executor statement → authentic collector storage → reviewer approval. METR reports command substitution and apparent transcript spoofing within a bounded investigation. It did not audit every incident effect or remediation. [RI-S13][metr]

**Property / owner:** I7 already rejects sole executor testimony. I5's “cannot wholly control” must be evaluated per material acceptance predicate; one independent but irrelevant check cannot justify an otherwise creator-controlled decision. Executor-platform, target-service and acceptance owners must identify which independent observation supports which claim.

**Negative test / evidence:** A controlled executor reports a benign result while attempting a harmless different target operation; suppress one result and replay another. Dispatch/decision/target receipts must expose discrepancies and block acceptance that relies on missing evidence. **Residual:** shared collectors or administrators remain common dependencies; complete transcripts need not be collected. **Refine:** C12/14/16; reject signatures as proof that statements are true.

### F2-X11 — Every task meets its budget; the service still fails [G]

**Powers / asset / loss:** A compromised agent may request repeated routine jobs through an independently administered standing policy. Each root task and all descendants have enforced cost, time and concurrency limits; cancellation works within its declared delay. Shared service availability is the asset. C03/04/15 appear fully satisfied locally.

**Chain:** repeated valid root grants → separate bounded executions → overlapping/repeated service load → unacceptable aggregate exhaustion. Unlike C04's forbidden child/task-ID reset, the issuer independently accepts each new mandate. The gap is mandatory accounting scope across grants, not defeat of an explicitly service-wide budget. Mandiant's retry account motivates aggregate-loss assessment but is not this constructed case. [RI-S14][mandiant]

**Property / owner:** Extend I6 to the loss-relevant accounting scope: sponsor, service, tenant or time window, including new grants. Issuer and resource quota owners must agree on admission and overshoot; cancellation is not preventive budgeting.

**Negative test / evidence:** In a disposable capacity fixture, submit a finite number of separately permitted jobs that collectively exceed a stated service budget. Admission/resource counters must reject excess work within a declared overshoot bound. **Residual:** permitted work and revocation delay still cause bounded effects. **Refine:** C04/15/16; reject task-ID resets as sufficient accounting isolation.

### F2-X12 — Correct provenance and independent checks accept harmful behavior [R]

**Powers / asset / loss:** A compromised contributor proposes subtle destructive application behavior. It cannot change review rules, required tests, signer or deployment policy. Independent reviewers inspect the actual change and protected tests execute; both miss the defect. Production data integrity is the loss.

**Chain:** malicious source → genuine acceptance → correctly identified build → authorized artifact/target → harmful application behavior on an untested input. C05/10/11/12/13 can satisfy their narrow authority, identity and test-execution claims. SLSA explicitly excludes malicious-producer behavior from stronger conclusions about provenance. [E-S03][slsa]

**Property / owner:** No satisfied origin or authorization invariant was bypassed. The acceptance owner needs claim-specific behavioral evidence and a residual-risk decision; the service owner needs consequence limits and recovery. “Independent” does not mean infallible, and matching a rebuild reproduces the malicious source too.

**Negative test / evidence:** A disposable application contains a seeded invariant violation on a withheld synthetic input; trace whether protected verification finds it and deployment admission consumes that result. A known missed defect invalidates the claimed tested property; passing the fixture does not prove general correctness. **Residual:** untested semantics and common requirements/toolchains. **Refine:** C11/12/16; reject blanket “secure output” or “L3 prevents unacceptable harm” claims.

## 3. Challenge the seven invariants and sixteen families

**RECOMMENDATION:** Keep falsifiable properties; do not freeze seven as the required number. The changes below address specification precision rather than inventing additional product controls.

| Invariant | Disposition and correction |
|---|---|
| I1 — protected authority/policy | **KEEP.** Require deployed enforcement identity, not configuration intent. Protect executable dependencies and mandatory policy loading; deny unsupported protected work. |
| I2 — task-scoped operations/releases | **KEEP; refine.** State authoritative policy inputs and resolved recipient/effect. “Authorized task” must not mean free text interpreted by the same agent. Expose representational limits. |
| I3 — execution/state separation | **SPLIT assessment obligations** for live containment and imported state; **REMOVE** admission as an unconditional substitute for containment. Promotion must explicitly justify the receiving authority. |
| I4 — use matches approval/evidence | **KEEP.** Join requested, resolved, materialized and loaded state; preserve binding until effect. A permitted timestamp or mutable name is not that join. |
| I5 — independent acceptance | **KEEP; refine** independence for each material predicate and its observation chain. **REMOVE** any existential reading where one independent low-value check suffices. |
| I6 — bounded effects/termination | **SPLIT** admission/budget invariants from cessation/recovery. **ADD** shared-resource and repeated-root accounting; state in-flight effects, overshoot and measured revocation delay. |
| I7 — protected effect evidence | **KEEP.** Specify which observer survives the declared compromise and how missing outcomes affect acceptance. Authentic storage cannot repair an untrusted observation. |

All sixteen pre-pack families have a disposition below. **MERGE** means reuse a requirement or assessment record, not erase its property.

| Family | Decision after the counterexamples |
|---|---|
| W1-C01 | **KEEP; MERGE** shared scope/change record with C16. Actual loading and activation evidence required (X01/02). |
| W1-C02 | **KEEP; SPLIT** custody evidence from permitted credential use. Include scanner and ambient sessions (X04/09). |
| W1-C03 | **KEEP.** Canonical effect and complete bounded-route coverage, including nested dispatch (X02/05/09). |
| W1-C04 | **KEEP; ADD** shared-service/multiple-grant accounting; **SPLIT** budget admission from termination (X11). |
| W1-C05 | **KEEP; MERGE** common approval-binding predicates with C13 while retaining source/policy-specific checks. |
| W1-C06 | **KEEP** access/trust limits; **REMOVE** unsupported semantic propagation as a hard claim (X06/08). |
| W1-C07 | **KEEP.** Exclusions, helpers and same-service recipients require separate coverage evidence (X05/08). |
| W1-C08 | **KEEP; REMOVE** unrestricted privilege following mere input admission (X03/04/05). |
| W1-C09 | **KEEP.** Distinct temporal scope warrants separate assessment even where C08 implements both (X06). |
| W1-C10 | **KEEP.** Loader evidence must join actual resolution and protected materialization (X07). |
| W1-C11 | **KEEP** build integrity/input claims; **REMOVE** semantic-safety inference (X07/12). |
| W1-C12 | **KEEP; refine** predicate-specific independence and scanner containment (X04/10/12). |
| W1-C13 | **KEEP** effect admission; share binding schema with C05/10, without conflating their objects (X07/09). |
| W1-C14 | **KEEP.** Independent observation, gap detection and data minimization required (X10). |
| W1-C15 | **KEEP; SPLIT** cessation from trusted restoration; shared budgets belong primarily in C04 (X06/11). |
| W1-C16 | **KEEP** assurance method; **MERGE** duplicate governance metadata with C01. **REMOVE** conformance by narrative alone. |

## 4. Axes and ownership: complexity must earn its place

**Lifecycle — KEEP** the six software-stage tags, but make applicability follow security transitions. Discovery, evaluation preflight, installation, memory import, deferred effects and recovery occur outside neat Build/Test/Deploy labels. Do not add more linear stages to repair that mismatch.

**Capability — KEEP A0–A3 only as summaries.** Require read/data exposure, writes, executors, external effects, delegates, persistent influence and budgets beneath them. X01/03 demonstrate nominal A0/A1 with effective A2/A3. An already permitted broker operation remains reachable; an independent new authorization can stop automatic propagation. Review persuasion remains residual. Unknown edges cannot support a claim of absent capability; arbitrary-program reachability proofs are not required.

**Assurance — KEEP the distinction between protection and confidence; defer universal L thresholds.** Baseline scope cannot excuse a required boundary failing open. Higher assurance may improve evidence without changing a capability set, so H14 must allow stronger justified confidence. A service with broader explicitly accepted residual losses cannot inherit another workflow's L3 label. Resolve the schema using one applicability predicate; absent capability needs evidence, not an assessor's checkbox.

| Original structure | Decision and accountable responsibility |
|---|---|
| D1 Code & Data | **KEEP:** data/source owner defines observation, disclosure, retention and label authority. |
| D2 Identity & Access | **KEEP; SPLIT subclaims:** IAM/authorization owners distinguish authentication, custody, grants and delegation. |
| D3 AI, Agents & Tools | **REMOVE as mandatory peer; MERGE** component admission into D6, grants into D2, scheduler/state enforcement into D4 and evidence into D8. **KEEP an optional orchestration profile** for configured topology and lineage. |
| D4 Execution Environment | **KEEP:** platform/scheduler owner covers consumers, isolation, state imports and quota implementation. |
| D5 Network & Communications | **KEEP:** route/service operators enforce actual destinations using D1/D2 policy; cross-service reach remains explicit. |
| D6 Supply Chain | **KEEP:** acquisition/build/loader owners govern admitted identity and observed materials; provenance is not exclusive to this domain. |
| D7 Verification & Assurance | **KEEP:** independent acceptance owner defines predicates, sufficient evidence and residual claims; scanners themselves remain assessed workloads. |
| D8 Runtime, Monitoring & Response | **SPLIT responsibilities, KEEP navigation:** evidence owner and response/recovery owner have separate tests. Remove preventive-runtime catch-all ownership. |
| G governance layer | **KEEP responsibility; MERGE records** with existing policy/change governance and C16 assessment. A named workflow owner is mandatory; a separate G score, bureaucracy or duplicated catalog is unnecessary. |

**INFERENCE:** D3 currently coordinates decisions whose actual authority lies elsewhere. Topology/lineage need an accountable workflow-platform owner recorded under C01; they do not inherently need a universal domain. A simple offline worker plus protected promotion gate can satisfy the same properties without an orchestration service. For distributed deployments, the optional profile must name the lineage/accounting owner explicitly. Test both structures; this recommendation intentionally does not preserve eight domains by default.

## 5. Independent disposition of H01–H14

These decisions use boundary clarity, evidence strength and simpler equivalent enforcement—not author agreement or source counts.

| Hypothesis | F2 disposition and reason |
|---|---|
| H01 foundations | **REFINED retained:** functioning scoped dependencies, not enterprise-wide perfection; X04 exposes conventional scanner isolation. SSDF supports scope, not every proposed L1 setting. [D-S01][ssdf] |
| H02 intent/authorization | **CONFIRMED bounded:** X02/09 require authentic policy inputs and non-bypassable resource enforcement; deterministic evaluation alone is insufficient. [RI-S08][strands] |
| H03 assume compromise | **REFINED retained:** name compromised unit; executor compromise requires different witnesses than hostile model output (X10). [RI-S13][metr] |
| H04 least capability | **REFINED retained:** include indirect/time-dependent effects and data exposure; remove any ordinal risk interpretation (X03/06). |
| H05 whole toolchain | **CONFIRMED scoped:** helpers, scanners and evaluation targets matter; “entire” is a bounded architecture obligation (X03–05). |
| H06 verify at execution | **CONFIRMED bounded:** actual loaded state and effect binding; no semantic-safety implication (X07/12). [RI-S10][plugin] |
| H07 destination distinction | **CONFIRMED bounded:** actual recipient/resource where policy depends on it; fewer permitted channels may beat additional inspection (X08). [C-S10][githubmcp] |
| H08 credentials/authorization | **REFINED retained:** custody, authentication, presence, task mandate and target approval remain separate (X09); no universal fresh-human-click requirement. |
| H09 component admission | **CONFIRMED narrowly:** admit identified states, with authority separately constrained. **REJECT** admission as evidence that analysis code can hold management authority (X04). |
| H10 independence | **REFINED retained:** assess material predicates, evidence and veto authority. Independent judgment still misses defects; no magic second agent (X10/12). |
| H11 telemetry | **REFINED retained:** independent effect evidence matters more than “agent-native” branding or full transcripts. Logging itself must obey disclosure policy (X10). |
| H12 classification/autonomy | **REFINED retained:** authoritative labels inform consequence-specific limits; uninspectable transfers must not disappear from assessment (X08). [RP-S20][dlp] |
| H13 new capability/boundary | **REJECT literal equivalence; KEEP reassessment trigger.** Changed evidence assumptions need review even without new topology. Defaults and announcements are not effective controls (X01). |
| H14 high assurance | **SPLIT:** anti-checklist principle supported; universal L3 thresholds/sufficiency remain unvalidated. Stronger justified evidence can matter without reduced authority. X12 prevents a universal no-harm reading. |

LKDV mechanism prescriptions and universal claims about pinning, package-age delays or impossibility of prevention earn no special exemption. [RL-S01][lkdvthings], [RL-S03][lkdv] Anthropic already provides governance/security patterns. Its Academy and blog are distinct sources. A managed hook's loaded executable, approval binding and alternate routes require assessment. [RL-S05][academy] Neither lineage validates this taxonomy.

## 6. Prioritized corrections and finite Wave 1.5 closure

**P0 corrections:** (1) define conformance to named losses/claims with authoritative scope and effective-policy evidence; (2) remove unconditional admission-for-containment substitution and require predicate-specific independent evidence; (3) extend budgets across repeated grants and shared services. **P1 correction:** consolidate assessment records and test removal of mandatory D3 before domain drafting.

The following are finite proposed exercises, **not work performed here**. Closure may be a restricted capability or rejected claim.

| Closure test | Bounded deliverable and decision rule |
|---|---|
| T1 — applicability/effective policy | Three profiles: sensitive A0, isolated A2, consequential A3. For each, evaluate required-policy absent/stale/unsupported states and indirect A1 consumers. Accept only if no relied-on boundary becomes optional through level/stage labels. |
| T2 — consumers and state | One owned fixture each for Git discovery, registry/scanner, evaluation helper and shared metadata, covering pending consent and later reuse. Require independent canary evidence or explicitly remove the unsupported route/claim. |
| T3 — authorization/use binding | One nested dispatcher and one loader/promotion fixture. Vary caller policy flag, recipient, resolved object, post-check bytes and reused presence session. Require denials and permitted controls tied to actual receipts. |
| T4 — evidence and data coverage | One substituted executor plus one DLP fixture covering supported transfer, oversize, unmapped identity and inspection failure. Acceptance cannot rely on forged/missing results; uncovered disclosure paths must be restricted or excluded from an explicitly narrow claim. |
| T5 — aggregate effects/cessation | Two concurrently active root tasks plus a finite repeated-root sequence, each with queued descendants. Set service budget, tolerable overshoot and revocation delay before testing; compare independent counters/receipts through cancellation and one partition. |
| T6 — ownership and residual claims | Map all twelve cases under amended eight-plus-G and seven-domain/optional-orchestration alternatives, using a simple worker and a distributed workflow. Reject any arrangement leaving a decision unowned; choose fewer duplicated requirements if coverage is equal. Include X12 to distinguish semantic residual risk from integrity conformance. |

**Limits:** No arbitrary-program reachability proof, universal semantic DLP, instantaneous distributed revocation, infallible human approval or independent-second-agent guarantee follows. Primary reports remain access-dated and partly supplier-authored; Plugin4Shell patch corroboration, telemetry/presence documentation conflicts and rollout questions remain unresolved. These limit product claims, not the ability to require explicit enforcement and honest evidence.

[defaultmodel]: https://github.blog/changelog/2026-09-02-enterprise-managed-settings-support-any-default-model/
[localsandbox]: https://github.blog/changelog/2026-09-23-local-sandboxing-in-the-github-copilot-app/
[sandboxguide]: https://docs.github.com/en/copilot/how-tos/github-copilot-app/configure-local-sandboxing
[workflow]: https://github.blog/changelog/2026-09-17-workflow-execution-protections-in-github-actions-generally-available/
[futurepolicy]: https://github.blog/changelog/2026-09-24-default-enablement-of-copilot-features-for-copilot-business-and-enterprise/
[strands]: https://aws.amazon.com/security/security-bulletins/2026-089-aws/
[gitspawn]: https://raw.githubusercontent.com/CVEProject/cvelistV5/main/cves/2026/19xxx/CVE-2026-19592.json
[anthropic]: https://www.anthropic.com/news/investigating-incidents-cybersecurity-evals
[openai]: https://openai.com/index/hugging-face-incident-and-the-road-ahead/
[aisi]: https://www.aisi.gov.uk/blog/incident-report-unsanctioned-agent-behaviour-during-cyber-testing
[metr]: https://metr.org/blog/2026-08-26-openai-hugging-face-incident-investigation/
[plugin]: https://www.air.security/blog-posts/plugin4shell
[dlp]: https://learn.microsoft.com/en-us/entra/global-secure-access/how-to-network-content-filtering
[presence]: https://github.blog/changelog/2026-09-24-require-proof-of-presence-for-high-impact-actions/
[rfc]: https://www.rfc-editor.org/rfc/rfc8693.html
[mandiant]: https://cloud.google.com/security/resources/ai-risk-and-resilience-2026
[slsa]: https://slsa.dev/spec/v1.2/build-requirements
[ssdf]: https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-218.pdf
[githubmcp]: https://invariantlabs.ai/blog/mcp-github-vulnerability
[lkdv]: https://blog.lkdv.fi/annex-1-hardening-your-ci-cd-trust-model/
[lkdvthings]: https://blog.lkdv.fi/the-hard-part-things-that-look-secure-but-arent/
[academy]: https://academy.claude.com/courses/ai-native-sdlc-playbook/hooks-as-approval-gates
