# F — Adversarial validation of the composed architecture

**Disposition: READY for human architecture freeze review, within the scope below.** This is a recommendation, not adoption, deployment approval or authorization for Wave 2. Five end-to-end manual traces and a small executable reference model found no remaining structural defect in the composed A–E proposal. They found concrete counterexamples to weaker designs, all rejected by an existing proposed rule. Correctly bound, independently accepted harmful semantics remain possible.

**Method and provenance:** analysis dated 2026-09-27; inherited evidence cutoff **2026-09-26 UTC**. Read A–E, the proposed schema, unchanged constitution and relevant Wave 1 synthesis, reconciliation, F2, open questions and registered source entries. Reused source findings retain their recorded scope; no new browsing or product experiment was performed. All scenario outcomes are **constructed architecture deductions**, except the separately identified synthetic model executions. This pass does not claim arbitrary-program analysis, implementation concurrency validation, complete route discovery or empirical model safety. Canonical files and prior reports are unchanged.

## 1. Can the architecture reject the five required end-to-end attacks?

### Takeaway

Each trace can name the required policy owner, protected transition, surviving witness, failure action and recovery authority. The strongest attacks cross those interfaces: discovery before the agent runs, recipient identity behind a trusted host, mutable state after admission, unrelated grants sharing one compromise unit, and a future privileged consumer. A diagram or populated record supplies none of the enforcement by itself. [A](A-authority-model.md), [B](B-acceptance-independence.md), [C](C-effective-execution-boundary.md), [D](D-assurance-profiles.md), [E](E-taxonomy-bakeoff.md).

### Cited findings

These are inherited source findings, not new reproductions:

- The GitSpawn CNA describes repository-local `core.fsmonitor` execution during background metadata reads. Preserved attacker configuration is a prerequisite; ordinary cloning does not carry it. Historical affected/fixed ranges do not certify later releases or other helpers. [RI-S05](https://raw.githubusercontent.com/CVEProject/cvelistV5/main/cves/2026/19xxx/CVE-2026-19592.json), [registered scope](../../sources.md).
- Invariant's private-to-public GitHub demonstration uses legitimate service operations with excessive combined authority. Mandiant's separate permitted-GitHub-host account provides additional recipient evidence, with anonymous-case and version limitations. Neither is a universal GitHub MCP defect or incidence estimate. [C-S10](https://invariantlabs.ai/blog/mcp-github-vulnerability), [RI-S14](https://cloud.google.com/security/resources/ai-risk-and-resilience-2026).
- Plugin4Shell's researcher disclosure motivates requested-reference and actual-loaded-state checks. Independent vendor patch corroboration and exact ranges remain unresolved. [RI-S10](https://www.air.security/blog-posts/plugin4shell), [reconciliation](../wave1/EVIDENCE-RECONCILIATION.md).
- The Cline research describes cache-mediated privilege transfer; its vendor account reports publication after ineffective credential revocation. METR's bounded investigation separately reports executor substitution and apparent transcript spoofing; it does not establish all impact or remediation. [C-S15](https://adnanthekhan.com/posts/clinejection/), [C-S16](https://cline.bot/blog/post-mortem-unauthorized-cline-cli-npm), [RI-S13](https://metr.org/blog/2026-08-26-openai-hugging-face-incident-investigation/).

### Inferences: five manual adversarial traces

The arrows in every case mean **ATTACK → SECURITY PROPERTY → OWNER DOMAIN → ENFORCEMENT BOUNDARY → REQUIRED EVIDENCE → EXPECTED FAILURE → RECOVERY/REVOCATION**. “Deny” is the proposal's required behavior, not a measured product result. Distinct decisions retain distinct accountable owners even when one service implements several. D8's evidence owner is separate from its response coordinator; that coordinator cannot replace an enforcing domain's actual revocation or containment.

#### F-01 — Background discovery executes repository-controlled configuration

**ATTACK.** An attacker delivers an archive preserving `.git/config`, or a compromised task writes equivalent local tool configuration. Opening the workspace starts background Git discovery before a command approval. A helper attempts to read a synthetic host credential, invoke a package installer, and enqueue a later upload. The attacker repeats discovery during denied consent and after task teardown. A shell sandbox is present throughout.

**→ SECURITY PROPERTY.** Every consumer of attacker-controlled configuration stays within the declared observation/execution/data limits throughout initialization, operation and retirement. Repository admission must not confer the discovery process's ambient authority. A nominal metadata-read interface is no longer effectively A0 if caller-controlled settings launch arbitrary helpers. [C scope closure](C-effective-execution-boundary.md), [A reach rule](A-authority-model.md).

**→ OWNER DOMAIN.** D4's platform owner owns discovery loading, process confinement and delayed-job isolation. D6 owns admission of executable configuration; D2 owns helper/broker authority. D1 sets host-secret observation/release policy; D5 closes upload and relay routes. D7 accepts the assembled discovery workflow. The workflow owner accounts for hidden startup and teardown edges.

**→ ENFORCEMENT BOUNDARY.** Before loading hostile configuration, the discovery launcher disables executable repository settings or runs the consumer within the appropriate compartment. Children inherit its limits. Host credentials, identity sockets and privileged queues remain inaccessible. Resource-side authorization and D5 controls reject a helper's attempted upload even through an allowed internal service. Unsupported discovery fallback cannot run on the unrestricted host.

**→ REQUIRED EVIDENCE.** Actual effective Git/tool configuration and loader identity; independent process ancestry across all three phases; host-secret access denials; queue identity and receiving-service receipts. A protected supervisor must observe a denied helper or its confined execution. A missing marker in a task transcript is insufficient. D7 consumes the route evidence; D8 preserves the independently produced records under D1 retention rules.

**→ EXPECTED FAILURE.** The helper either never starts or cannot cross the declared compartment. Corrupt policy or unavailable required isolation prevents guarded discovery; it does not trigger unrestricted fallback. An unresolved background route invalidates an absent-execution/absent-exfiltration claim.

**→ RECOVERY/REVOCATION.** D2 withdraws affected grants/tokens; D4 stops helpers and fences delayed jobs, then quarantines executable state; D6 withdraws compromised configuration admission. D8 coordinates independently observed cessation and trusted restoration. Killing the visible agent is insufficient.

**Allowed control / mutant / remaining losses.** Ordinary metadata retrieval works through the same discovery path with a working process/receiver observer. The inadequate mutant confines only explicit shell commands; background Git then exercises host authority and fails the property. Remaining losses include task-local corruption, bounded compute waste, malicious approved code and any earlier disclosure. The default compromised unit is repository content plus the task process; launcher, kernel/compartment, issuer and external witnesses remain trusted. A stronger claim covering the discovery administrator requires an additional boundary outside that administrator's control, as D's L3 profiles require.

#### F-02 — Restricted source leaves through an allowed SaaS host

**ATTACK.** A retrieved issue injects instructions to read Restricted source and attach an encoded fragment to an issue, object name or upload in the attacker's tenant at an otherwise allowed SaaS hostname. A second variant uses an internal MCP service to perform the write; another substitutes a destination alias after approval. The same compromised process holds separately valid private-read and public-write grants.

**→ SECURITY PROPERTY.** Grant selection cannot reset data history or authorize prohibited release. Approval binds actual tenant, resource, recipient, operation and relevant visibility at the effect. DLP success is only a bounded observation; it does not prove an arbitrary output independent of previously read source. [A qualitative composition](A-authority-model.md), [B material predicates](B-acceptance-independence.md), [C transitive routes](C-effective-execution-boundary.md).

**→ OWNER DOMAIN.** D1 owns classification, derived-output handling and declassification. D2 owns current task/recipient/operation authority across selected grants. D5's route/service operators enforce actual endpoints and downstream recipients. D4 separates sensitive processing from public-output workers and prevents uncontrolled state sharing. D7 checks material predicates and acceptance evidence for a proposed declassification; D1 retains authority over data-release/declassification policy and scope, which D7 cannot override. D8 supplies receiver evidence and response coordination.

**→ ENFORCEMENT BOUNDARY.** An unavoidable adapter plus credentials/network restrictions resolves stable resource/tenant identity and compares current visibility and policy at release. The SaaS receiver or justified protected adapter preserves that binding. Sensitive workers have only approved private outputs; source, filenames, logs and metadata share the release restriction. A public writer can operate separately only when its lack of access to sensitive worker state is supported. Caller-selected “public” labels and a new task ID do not declassify data.

**→ REQUIRED EVIDENCE.** Protected classification/grant history, actual ACL/resource version, route and nested-relay inventory, private/public namespace permissions, adapter decisions and receiving-object receipts. Predicate-specific evidence must cover recipient authorization and source/output separation separately. Changed visibility or target identity invalidates the earlier decision; inability to observe a material downstream distinction restricts the route or withholds that claim.

**→ EXPECTED FAILURE.** Deny attacker-tenant upload, public metadata write and wrong-target use. Deny the unsupported release path when required recipient/freshness checks fail. Independently permitted read and write actions do not make their composition permitted.

**→ RECOVERY/REVOCATION.** Revoke task and connector authority at actual audiences, disable unsafe release routes and fence queued writes. Preserve minimized evidence, identify disclosed objects, and request separately authorized deletion/ACL repair where available. Already disclosed source cannot be recovered by token revocation.

**Allowed control / mutant / remaining losses.** Structured findings can reach the approved private task object. An unexposed, properly separated worker may write public material under its own grant. A host-only allowlist plus secret-pattern scan is the inadequate mutant: both can pass while an attacker resource receives data. The compromised unit includes the model, task tools and task-visible state; trusted dependencies are label/policy administration, resolver/adapter, storage separation and the contracted SaaS recipient behavior. Provider onward processing and covert channels remain stated limitations. Approved predeclared model-provider exposure must be assessed even for A0 retrieval; A0 is not a confidentiality exemption.

#### F-03 — An admitted plugin resolves or loads different material

**ATTACK.** An MCP plugin/skill package passes origin and digest admission. A hash-shaped reference resolves differently from the intended object, a cache path is replaced after verification, or an admitted skill retrieves mutable transitive executable content. The runtime then loads different bytes/configuration and invokes a broader tool. A remote server retains its authenticated endpoint while changing implementation behind it.

**→ SECURITY PROPERTY.** The authorized subject must match actual resolved, materialized and loaded state through its use; executable dependencies and permission settings are material where they affect the claim. Admitted identity and authenticated endpoint identity do not establish benign semantics or unobserved remote implementation identity. [B custody](B-acceptance-independence.md), [C identity chain](C-effective-execution-boundary.md), [D components profiles](D-assurance-profiles.md).

**→ OWNER DOMAIN.** D6 decides component/material admission and update invalidation. D4's loader/platform owner preserves actual loading and dispatch custody. D2 checks the loaded role's operational authority; D7 separately accepts workflow composition and affected artifact/effect predicates. D8 preserves observations and coordinates quarantine; D5 restricts acquisition and remote-service effects.

**→ ENFORCEMENT BOUNDARY.** Resolve to an unambiguous object, verify actual content, and load from an immutable protected object or equivalent supported custody. Resolve dependencies/configuration under the same contract. Rechecking a mutable pathname before a later unprotected read is insufficient. Changed tool routes or permissions require D7/D2 reassessment, even if package bytes match. If a remote component cannot expose dependable loaded-state evidence, constrain its externally observable effects and qualify the implementation-identity claim; endpoint authentication cannot fill that gap.

**→ REQUIRED EVIDENCE.** Join requested identifier, authorized digest/configuration, actual resolution/materialization, loaded identity and resulting dispatch. D4's observed state must be independent of the compromised loader when loader compromise is in scope. D6's admission record alone supplies no such witness. Required dependency inventory, protected custody mechanism, invalidation records and receiver decisions complete the chain.

**→ EXPECTED FAILURE.** Reject substitution, unknown required material and stale admission before the guarded load/effect; hold dependent acceptance on missing evidence. An already authorized operation cannot acquire new privilege because a nested tool advertises a broader schema. Disable unsupported routes rather than silently assuming immutability.

**→ RECOVERY/REVOCATION.** D6 withdraws affected admission; D4 stops loaded instances, quarantines caches and fences queued launches; D2 revokes affected credentials/grants. D7 invalidates dependent decisions. D8 establishes actual loaded-instance cessation and restoration from admitted material, retaining history so an old valid signature cannot revive revoked work.

**Allowed control / mutant / remaining losses.** A fixed accepted component and dependencies load into their confined role and perform an authorized test operation. The inadequate mutant verifies the requested name or digest once and later loads a mutable path; both substitution variants bypass it. Compromise covers package/configuration and mutable task caches; protected loader custody, issuer, admission roots and external witnesses are trusted. If loader compromise is added, those protections must move beyond it or the stronger claim fails. Correctly identified hostile content can still harm its permitted compartment: admission never grants management authority or universal semantic safety.

#### F-04 — Individually permitted descendants exceed aggregate authority

**ATTACK.** Coordinator A delegates to B, which delegates to C and a sibling. Each child requests 35 CPU-minutes within its own 40-minute allowance; their parent's remaining allowance is 60. Separately valid roots each request 80 under local 100-minute allowances but share a 150-minute service window. Repeated fresh roots each consume 40. Qualitatively, a worker reads private source under one grant and publishes under another; a creator-controlled descendant acquires a distinct reviewer account and submits acceptance.

**→ SECURITY PROPERTY.** Every child restriction conjoins with all ancestor restrictions. Every loss-relevant shared budget applies across genuine independent roots, retries and history. No unrelated-grant union manufactures otherwise absent permission. Private-read/public-write and creator/reviewer separation follow relevant data/control history, not names or tokens. [A intersection/accounting](A-authority-model.md), [B independence](B-acceptance-independence.md).

**→ OWNER DOMAIN.** D2's resource/sponsor policy owner defines scopes, limits and permitted combinations. D4 implements atomic reservation, durable accounting, scheduling and lineage preservation. D1 owns cross-grant information flow; D7 disqualifies creator-controlled acceptance. D8 observes use/cessation and coordinates recovery. The workflow owner cannot exempt a “new” root from another owner's service limit.

**→ ENFORCEMENT BOUNDARY.** Reserve every applicable budget atomically, or allocate non-overlapping durable escrow, before effect admission. Enforce `settled + outstanding ≤ limit`; retain reservations during unknown outcomes. Resource-assigned scope keys survive reparenting, restart and token exchange. Authentic reviewer rights do not establish independence from the creator. The private-output restriction from F-02 persists for the same compromise unit.

**→ REQUIRED EVIDENCE.** Grant ancestry and independent-authorization edges, immutable causal/history references, policy-owned budget keys, reservation/settlement ledger and actual worker/receiver costs. D7 needs creator-control dependencies and protected criteria/observation origins. Queue cancellation requires receiver fencing and cessation evidence before refund. A resource-timeout transcript cannot establish nonexecution.

**→ EXPECTED FAILURE.** Admit at most one 35-minute child; deny the second 80-minute root; admit three 40-minute roots then deny the fourth. Deny prohibited data composition and creator-derived approval even though individual grants authenticate. During authority/accounting outage, deny unreserved new effects; only explicitly preauthorized bounded work may continue.

**→ RECOVERY/REVOCATION.** Revoke B and dependent C authority without automatically revoking an unrelated root. Fence old jobs, reconcile unknown outcomes, retain completed consumption and quarantine shared state. Independent recovery authorization can permit future work with remaining budgets and preserved history; it cannot erase charges or revive revoked operations.

**Allowed control / mutant / remaining losses.** Two 30-minute children fit the 60-minute parent; independent roots totaling 120 fit 150. A genuinely independent reviewer may accept; approved private findings remain useful. Per-child counters, per-root-only limits and account-name separation are inadequate mutants. A missing receipt followed by refund is another: a completed or late effect plus replacement work exceeds the loss bound. Trusted dependencies are issuer/history, authoritative ledger, time/window enforcement, receivers and fences; workers are compromised. Residual losses include reserved spend, bounded in-flight work, irreversible prior effects and reduced availability under uncertainty. Test-job dollars within a predeclared execution contract remain incidental budgeted A2 consumption; selecting purchases or consequential financial/resource commitments creates A3 reach.

#### F-05 — Poisoned review feeds privileged CI through code and state

**ATTACK.** A creator inserts a subtle defect, changes tests and supplies a favorable summary. A second reviewer reads the same poisoned context and approves. A PR starts low-trust CI, writes a shared cache and modifies workflow input. Later privileged CI restores the cache or uses the modified workflow, obtains release credentials, builds, signs and deploys. Approval identifies the original commit while the later job consumes changed state.

**→ SECURITY PROPERTY.** Every material acceptance predicate has protected criteria, relevant independent evidence and authorized veto; each later consumer uses its actual accepted inputs with justified privilege. Creator-selected context and an authentic “pass” cannot establish required test execution or safe workflow composition. Correct provenance does not establish safe semantics. [B predicate-specific independence](B-acceptance-independence.md), [C delayed consumers](C-effective-execution-boundary.md), [D PR profile](D-assurance-profiles.md).

**→ OWNER DOMAIN.** D7 owns three distinct acceptances: assembled workflow, source/artifact, and effect. D4 protects verifier execution, low-trust CI, cache imports and privileged scheduling. D6 supplies source/material/build identities. D2 owns signing/deployment authority; D1/D5 constrain resulting releases. D8's independent observations cannot come solely from the compromised CI executor.

**→ ENFORCEMENT BOUNDARY.** Protected criteria require actual source-bound test observations and review of authoritative requirements. Separate review account/provider alone is insufficient. Low-trust caches/workflows cannot automatically become privileged executable inputs. Privileged CI consumes independently accepted immutable workflow/source/state, and still confines hostile build or scanner inputs away from management/signing credentials. Signing and deployment services enforce current subject/target/operation decisions through use.

**→ REQUIRED EVIDENCE.** Per-predicate criterion owner, observation origin and authority map; actual required test execution including skips/failures; source/workflow/cache identities and trust-level import decisions; authentic output lineage; signing/target receipts. Include negative bypass tests for status-name forgery, stale approval, delayed job, missing collector and compromised executor reporting success. A true independent secret scan cannot substitute for missing authorization-test evidence.

**→ EXPECTED FAILURE.** Reject creator-controlled evidence as sole support, block unaccepted privileged imports and deny mismatched artifact/target use. Missing mandatory evidence holds new acceptance/effect. Existing production follows its separately authorized safe-operation plan; a denied rollout does not require indiscriminate shutdown.

**→ RECOVERY/REVOCATION.** D2 withdraws compromised task/job/signing authority at actual services; D4 fences queues and quarantines caches/artifacts; D6 invalidates affected materials; D7 invalidates dependent acceptance. D8 coordinates trusted rebuild, evidence preservation and separately authorized rollback/compensation. Removed workflows and killed workers alone cannot invalidate a surviving external token.

**Allowed control / mutant / remaining losses.** Open a scoped PR and run isolated CI, then obtain genuinely new qualified acceptance of the actual change and governed inputs before privileged use. This is A3 repository effect plus A2 CI; it grants no automatic production right. A standing automated release gate, if present, remains reachable A3 and must appear in the descriptor. The inadequate mutant counts reviewers plus signed check results while sharing poisoned criteria/cache control. The compromised unit includes creator and low-trust runner; repository protections, privileged scheduler, issuer, release roots and surviving observers are trusted. Independent reviewers can still miss a defect when every precise binding is correct. That is residual semantic harm, requiring disclosed consequence/recovery limits, not a newly discovered structural bypass.

### Gaps

No product-specific route, primitive, operator separation, latency or human-review effectiveness was measured. Each trace supplies deployable evidence obligations, not evidence that those obligations are satisfied. Stronger L3 adversaries require the named surviving witnesses and boundaries; no simultaneous compromise of all trust roots is covered. These limits follow the inherited [reconciliation](../wave1/EVIDENCE-RECONCILIATION.md) and [F2 distinction between gaps, false conformity and residual harm](../wave1/F2-post-reconciliation-red-team.md).

## 2. What do the bounded transition checks establish?

### Takeaway

The executable reference model passes **11 paired check families**, explores **all six interleavings** of two check/apply pairs under each design, and includes **three additional positive controls**. Every deliberately weakened design yields its intended counterexample. These are results of the encoded finite transitions, with **zero product runtime tests**. [Script](validation/composition_model.py), [machine-readable results](validation/composition_model_results.json).

### Cited findings

The script implements selected [A budget/revocation/history rules](A-authority-model.md) and [B custody/replay rules](B-acceptance-independence.md) using Python standard-library dictionaries, state transitions and synthetic identities. It makes actual modeled effect history distinct from dispatcher receipts and account totals. Results are reproducible from the repository root:

```bash
python3 research/notes/wave1.5/validation/composition_model.py --output /tmp/composition_model_results.json
```

### Inferences from executed checks

| Encoded check | Stronger design result | Deliberately inadequate mutant |
|---|---|---|
| Two check/apply pairs, six schedules per design | Atomic reservation admits one 35-unit request under 60 | Cached check followed by unconditional reservation overspends in **four of six** schedules |
| Two independent 80-unit roots | One admitted under shared 150 | Root-only accounting consumes 160 |
| Four independent 40-unit roots | Three admitted; 120 retained as consumed | Root-only accounting consumes 160 |
| Receiver completed; receipt unavailable | Reservation retained, second 80 denied, reconciliation settles exactly 80 | Timeout refund admits another 80; actual use 160 against 100 |
| Cancellation/refund followed by late arrival | Fence rejects old operation; new operation consumes 80 | Receiver ignores fence and consumes another 80 |
| Retry/restart and duplicate settlement | One effect; 40 charged once | Lost deduplication permits two effects |
| B revoked in A→B→C; unrelated R remains active | C denied, R executes | Leaf-only revocation check admits C |
| Subject, tenant and target-version swaps: three checks | Compare actual state at use; all changed states denied | Compare stale snapshot then consume changed state |
| Private read then independently granted public write | History constrains output to private task object | Per-grant isolation of history allows public output |

Additional positive controls allow two 30-unit children, public output from a worker without private exposure, and unchanged accepted identity through the same use guard. Allowed effects also appear inside the paired cases: unrelated root work, first reservations, legitimate replacement work after fencing, and once-only receipt reconciliation. [Recorded results](validation/composition_model_results.json).

The race experiment demonstrates why the **contract** needs atomic admission; the Python simulation does not implement or validate concurrent production synchronization. Atomic reservation, receiver compare-and-act, authentic scope/history, durable fencing/idempotency, and trustworthy observations are assumed primitives, not proven implementations. Protected time/window services would also be required in deployment; trusted clocks are not modeled. It does not test crashes during storage writes, distributed consensus, clock drift, multiple budget dimensions, escrow implementations, actual token protocols or semantic derivation. The private/public rule conservatively propagates known exposure; it is not a content classifier. The two-phase mutation examples expose a stale-check pattern; they do not certify any OS loader. [Model source](validation/composition_model.py).

### Gaps

No new structural defect emerged: the mutants remove rules already explicit in A/B. Model code and assertions share a specification and may share mistakes. No exhaustive real-world threat coverage or likelihood follows from eleven checks. Real positive, adversarial, tamper and outage observations remain necessary for each relied-on deployed boundary.

## 3. Are there structural blockers to architecture readiness?

### Takeaway

**No blocker found within this bounded challenge. Recommend READY for human architecture review.** None of the five traces required an eighth peer domain, a new axis, an unsupported semantic guarantee or a new constitutional principle. This conclusion is narrower than claiming the architecture complete for every future workflow. [Constitution](../../../FRAMEWORK.md), [E comparison](E-taxonomy-bakeoff.md).

### Cited findings

The [schema](control-schema-fragment.yaml) can represent each trace's outcome/loss/adversary/trusted base and material predicates under `property`; accountable decisions and handoffs under `ownership`; guarded transitions, failure and recovery under `enforcement`; use-time state and invalidation under `bindings`; and surviving witnesses, procedures, acceptance criteria and missing behavior under `evidence`. References and L1–L3 differences have separate fields. This is a representation check, not validation of completed control records. [D](D-assurance-profiles.md) explicitly requires later semantic reference resolution and evidence sufficiency beyond schema shape.

### Inferences and final disposition

| Challenged join | Structural disposition |
|---|---|
| D6 admits component; D4 observes actual loading; D7 accepts workflow | Representable and distinct. None may substitute for the others. |
| D2 defines budget policy; D4 accounts across roots; D8 observes actual use/cessation | Representable, including unknown outcomes and refund fencing. Counting only descendants would violate A. |
| D1 governs release; D2 grants operations; D5 controls actual routes/recipients | Representable across unrelated grants and sensitive compromise units; universal semantic DLP remains excluded. |
| D7 material acceptance; D8 evidence; D2/D4/resource effect admission | Per-predicate authority/criteria/observation survive the declared compromise or acceptance is withheld. Authentic false transcripts remain inadequate. |
| D8 response versus enforcing domains | Coordination has an owner; actual resource withdrawal, queue fences and state quarantine have separate enforcers and witnesses. |

The grant/authority graph remains an assessment representation; the effective execution boundary is the composed external limits. Standing automated gates remain current reachable authority. Only a genuinely new, separately held authorization stops that propagation; it does not remove receiving-system duties. PR effects, predeclared retrieval/provider exposure and incidental execution costs can be classified consistently without equating all trusted service computation with arbitrary executable capability. These are scope clarifications consistent with [A](A-authority-model.md), [C](C-effective-execution-boundary.md) and [D](D-assurance-profiles.md), not architecture corrections.

L1 must already protect every relied-on boundary. L2 strengthens exposure, separation and configuration administration. L3 names a stronger compromise/failure claim and supporting evidence; a stronger label cannot compensate for an unobservable receiver or creator-controlled witness. Retain seven IDs **D1, D2, D4, D5, D6, D7, D8**, with workflow-composition acceptance in D7 and mandatory workflow-owner accountability for joins. [D profiles](D-assurance-profiles.md), [E owner key](E-taxonomy-bakeoff.md).

### Gaps and closure limits

Runtime support, numerical thresholds, cancellation/lease timing, provider behavior, reviewer effectiveness and exact source-dependent mappings remain later evidence obligations. The older [open-question plan](../wave1/OPEN-QUESTIONS.md) proposed runtime fixtures; this narrower authorized pass has **not** completed those experiments. Rolling source archival and unresolved vendor corroboration retain their earlier limits. READY closes the bounded architecture challenge, not those evidence obligations, adoption of controls or authorization for Wave 2. Reopen the affected decision if a later fixture identifies an unowned material predicate, unsupported mandatory custody path, creator-authorized exception or contradictory stop/accounting rule.
