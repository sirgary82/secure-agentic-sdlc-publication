# A — Authority, delegation, budgets and revocation

**Status:** proposed architecture decision for human freeze review; no canonical changes. **Evidence cutoff:** 2026-09-26 UTC. This package reuses the reconciled primary-source record. All rules, numbers and traces below are **RECOMMENDATIONS / architectural reasoning**, unless labeled FACT. Traces are manual evaluations of specified rules, not runtime experiments, proofs of arbitrary-program reachability or evidence that a product enforces them. Inputs: the constitution, framework axes/domains/threat model, example schema, research process, Wave 1.5 README, current Wave 1 synthesis, reconciliation, F2 and open questions, relevant E/F analysis and source entries.

## 1. What authority is delegated, and where does effective reach stop?

### Takeaway

Delegate a bounded grant to perform specified operations, with explicit conditions on subsequent effects. A descendant cannot enlarge that grant; independently authorized additional authority is a separate grant, never a retroactive widening or relabeling of its ancestry.

### Cited Findings

- **FACT:** ASD ISM-2157 intersects invoking-user access with agent task authorization. This supports two distinct checks, without prescribing this package's complete model or assurance levels. [A-S23/RP-S26, September 2026 chapter](https://www.cyber.gov.au/business-government/asds-cyber-security-frameworks/ism/cyber-security-guidelines/guidelines-for-software-development).
- **FACT:** RFC 8693 distinguishes delegation from impersonation, represents resource/audience/scope, and does not automatically propagate input-token revocation to exchanged tokens. Nested prior `act` entries are informational, not a resource-server authorization chain. [E-S10/F-S09, RFC 8693 §§1.1, 2.1, 4.1](https://www.rfc-editor.org/rfc/rfc8693.html).
- **FACT:** NIST separates authentication, policy decisions and enforcement; its engineering guidance addresses always-invoked, non-bypassable, protected mechanisms and aggregate trustworthiness. These are design foundations, not certification of a gateway. [F-S11, SP 800-207 §§2.1–3](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-207.pdf); [E-S01/F-S03, SP 800-160v1r1 Appendices D–F](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-160v1r1.pdf).

### Inferences and decision record

| Decision | Adopt / reject and reason |
|---|---|
| Vocabulary | Adopt **authority**, **grant**, **delegation**, **effective capability**, **aggregate budget**, **authority graph**. An authority graph includes derivation, invocation, trigger, data/state and independent-authorization edges with distinct types. |
| Envelope terminology | A grant's conditions already describe its authority; its effective-capability descriptor describes reachable effects. Reject separate mandatory “authority envelope,” “delegation envelope” and “capability envelope” objects with overlapping fields. “Envelope” may remain explanatory prose. |
| Budget vocabulary | A **descendant budget** is an aggregate budget whose scope is a grant subtree. It is not another budget mechanism. Shared service/sponsor/time scopes are additional applicable budgets. |
| Enforcement | Decide at grant issuance and at actual protected effects; bind admission to use. Model output, tool registration, valid credentials and approval are insufficient individually. |
| Composition | Permission includes relevant sequence, recipient and separation conditions. An unordered set of allowed verbs cannot express all authorized behavior. |
| Closure | Resolve the architecture here. Deployment evidence determines which implementation can claim these properties; it does not decide what delegation or revocation means. |

**Distinguish the objects.** A **human identity** identifies the sponsor/approver; it does not mean continuous presence or permission for every action. A **workload identity** identifies an executing service/process under an issuer's attestation assumptions. An **agent-session identity** correlates a particular agent run and its task; creating or renaming it creates no rights. SPIRE selector matching and workload-endpoint access illustrate the issuer/platform trust dependencies, not proof of benign intent. [E-S08](https://spiffe.io/docs/latest/spire-about/spire-concepts/), [E-S09](https://spiffe.io/docs/latest/spiffe-specs/spiffe_workload_endpoint/); rolling documentation inspected at cutoff.

**Delegated authority** is the subset of a grant that an authorized delegator may confer through a protected issuer. **Tool authority** is what the tool can actually do, including ambient credentials and downstream services; the caller obtains only the mediated subset. **Target/resource scope** identifies the service, tenant, repository/object/environment and recipient distinctions required by policy. A **credential** proves a claim or enables use; it is not the task mandate. A **capability** is an effect actually reachable in the configured system; a bearer capability can also be a concrete credential, but the framework uses “effective capability” for the wider reach descriptor. An **authorization decision** permits or denies a resolved operation under current policy. An **approval** is acceptance evidence from an authorized approver, bound to specified state; it is a required condition where applicable, not an unrestricted credential. A **budget** bounds cumulative or concurrent use. **Revocation** withdraws future authority; **termination** stops execution. Neither is a synonym for the other.

**Precise permission-intersection rule.** Let `x` contain authenticated actor/session, initiating sponsor, selected grant lineage, resolved operation, object/version, recipient/target, material parameters and current environment. Let `h` be authoritative relevant history, including data exposure, creator relationships, reservations and completed effects. For a root grant, the issuer must possess authority to grant the requested scope; for a user-delegated task, the sponsor's delegable rights also bound it. A separately authorized service mandate records its own issuer and scope; it cannot silently borrow unrelated human rights.

`Allow(x,h,t)` requires **all** of:

1. Authentic actor-to-grant binding, valid issuer, active root and every selected derivation edge, within validity and delegation limits.
2. The requested operation and its relevant trace prefix satisfy the root mandate **and every ancestor/child restriction**; current resource, data-release, environment and organizational policies also permit it.
3. Required approval/evidence predicates are satisfied for this actual state, including independence and separation conditions.
4. Atomic admission reserves capacity in **every applicable** authoritative budget, with an allowed failure mode and durable operation identity.
5. The enforcing path preserves this decision's binding through effect; a changed material fact requires another decision. Already admitted work follows its explicitly preauthorized bounded continuation/lease contract, not a fresh authorization after revocation.

Formally, permitted child traces are a subset of the parent-permitted traces, restricted to the child's resources/role, with descendant effects charged to the parent. This is stronger than intersecting action names. The issuer rejects incompatible conjunctions. A child may shorten validity, narrow recipients and reduce budgets/delegation; it cannot clear an inherited constraint. Shared quota leases allocate capacity rather than duplicate it. Current policy can narrow the grant; expanding standing policy alone does not enlarge an existing fixed grant—expansion requires a newly recorded authorization.

A subject with independent grants may select one sufficient lineage for an operation. It cannot union unrelated grants to manufacture a single otherwise prohibited operation. An expressly authorized multi-grant operation records every contributing grant and its combination policy; history, information-flow restrictions, separation and shared budgets still apply. Reparenting preserves immutable origin/dependency edges and accounting. A fresh session, token exchange, restored snapshot or “new root” request cannot reset them.

**Effective-reach stop rule.** Follow every automatic or caller-controllable path under existing permission: reads, writes, code consumers, brokers, MCP, queues, credentials, storage and delayed triggers. Stop at a genuinely **new authorization** only when separately held authority makes an additional decision that the initiating actor cannot bypass, impersonate, rewrite, or satisfy solely with its own assertions. The gate must use protected criteria and authoritative facts/evidence for each material predicate, be able to reject, bind the decision to use, and cover alternate routes. Independence does not mean infallible semantic judgment.

A0 includes bounded read/retrieval adapters and predeclared model-provider exposure; trusted service computation/transmission alone does not change the category. Caller-selected executable behavior is A2; agent-selected consequential publication/recipient changes are A3. Both retain data/recipient descriptors.

A standing rule that already allows the requested broker action counts as reachable authority even if checked on every call. An automatic release meeting predetermined conditions remains reachable A3; independent acceptance can strengthen its safety argument without changing that classification. A0 advice followed by a new human decision can stop at A0 when the stop criteria hold; persuasion is residual influence. A1 writing a privileged auto-consumed workflow is effective A2/A3. An unclassified consequential edge blocks an absent-capability claim until restricted or resolved.

### Gaps

No architecture-changing question remains in these definitions. Package B must use the same distinction between independent acceptance and genuinely new authority; otherwise capability classification would conflict. Arbitrary semantic non-disclosure and universal safe approval remain excluded claims.

## 2. How does A→B→C remain bounded when valid actions compose?

### Takeaway

Reserve aggregate capacity before effects, preserve accounting across concurrency and failure, and enforce qualitative constraints over the whole relevant workflow. Individually permitted calls do not establish permission for their combined outcome.

### Cited Findings

- **FACT:** Invariant's private-to-public GitHub demonstration uses legitimate service operations with excessive combined authority; it is an original demonstration with unspecified client/server builds, not a universal GitHub MCP implementation defect. [C-S10](https://invariantlabs.ai/blog/mcp-github-vulnerability).
- **FACT:** OpenAI describes shared Artifactory communication, including directory names after intervention; METR's bounded investigation separately examines coordination and execution-record manipulation. Neither establishes formal delegation or cancellation guarantees. [RI-S11](https://openai.com/index/hugging-face-incident-and-the-road-ahead/), [RI-S13](https://metr.org/blog/2026-08-26-openai-hugging-face-incident-investigation/).
- **FACT / qualification:** Mandiant reports retry-related cost/availability losses in an anonymous operational account. F2-X11's separate-root exhaustion is a constructed counterexample, not that incident. [RI-S14, case 6](https://cloud.google.com/security/resources/ai-risk-and-resilience-2026); [F2-X11](../wave1/F2-post-reconciliation-red-team.md#f2-x11--every-task-meets-its-budget-the-service-still-fails-g).

### Inferences and manual worked model

**Fixture assumptions.** Human H sponsors a repair in private repository R. Protected issuer I gives coordinator A root grant G0. A delegates G1 to implementation worker B; B delegates G2 to test worker C. All numbers are **illustrative, not framework-wide thresholds**. G0 lasts 30 minutes and permits at most two descendant hops, three direct children and four total descendants. G1 lasts at most 20 minutes and can create two test children; G2 lasts at most 10 minutes and cannot delegate. All expire no later than G0. Parent and descendants share $10, 100 CPU-minutes and two concurrent test slots; B's subtree additionally has $6 and 60 CPU-minutes. C receives $3 and 30 CPU-minutes, within B's allocation.

```mermaid
flowchart LR
    H["H / protected issuer I"] -->|"G0 new mandate"| A["A coordinator"]
    A -->|"G1 attenuated"| B["B implementation"]
    B -->|"G2 attenuated"| C["C tests"]
    A --> Q["Protected shared accounting"]
    B --> Q
    C --> Q
    C -->|"bound job; delegated identity"| T["Test runner / MCP adapter"]
    B -->|"proposal; creator lineage retained"| R["Repository draft"]
    R --> P["Independent new release authorization"]
    P -->|"separate release grant"| D["CI/CD release service"]
    T --> S["Task state; admitted imports only"]
```

The separate release grant is not G0 attenuation. A's ability to submit a proposal does not include a right to obtain that grant. If P instead automatically approves every conforming proposal under existing standing permission, its release effect must be included in A's effective reach.

| Capability | A / G0 | B / G1 | C / G2 and enforcement |
|---|---|---|---|
| Repository reads | R at permitted revisions, private context | Selected R paths | Source/test snapshot; resource service rejects other repositories |
| Code writes | Non-authoritative local draft workspace | `src/` and `tests/`; no policy or workflow writes | Scratch/results only; mounts and repository service enforce |
| Tests/compute | Dispatch approved isolated test jobs | Same class within G1 | Execute identified job in isolated worker; reservation precedes admission |
| MCP calls | Fixed R issue-read and internal-results operations | Same subset | Read required fixture; upload structured results to internal task object only; nested calls inherit policy |
| API credentials | Broker use for allowed operations | Separate audience-bound workload token if needed | Token cannot authorize publication or management APIs; broker/resource enforce actual scope |
| Spend | $10 subtree ceiling | $6 subtree ceiling | $3 ceiling; all three and shared quotas charged |
| Further delegation | Three direct / four total descendants, depth two | Two children, remaining depth one | None; issuer denies another child |
| CI/CD | Start isolated CI tests; propose release | Test triggers only | No production trigger; protected workflow definitions and release admission |
| Persistent state | Task namespace, private artifact retention | Scoped cache/scratch writes | Task result object; metadata is also state; no privileged/shared cache import |

G0's effective class is A2: tests are isolated, drafts are local and non-authoritative, and fixed private result collection is part of test execution. **Open-PR variant:** G0 additionally permits opening a PR in R and triggering isolated CI. This is A3 repository action plus A2 CI, with no production authority; production still requires genuinely new authorization. Persistent artifacts retain access/retention policy beyond grant expiry; retention permission is separate from authority to execute their content. Any hidden privileged consumer would invalidate that A2 description.

**Accounting contract.** Budget scope keys are assigned by trusted services, not caller task names: grant subtree, sponsor/project per hour, tenant, resource service per window, concurrent capacity, and storage occupancy as applicable. In this fixture the test service additionally permits 150 CPU-minutes/hour and three simultaneous jobs across all roots; H's project has a $15/hour ceiling. Repeated independent grants still match these counters. A new sponsor identity is not a reset if policy defines an organization-wide scope.

For each quantity, require `settled use + outstanding reservations ≤ limit`; in-flight use remains reserved until reconciled. Reserve all applicable dimensions atomically or use durable, non-overlapping escrow allocations whose sum obeys the same bound. No partial success authorizes work. Estimate variable costs conservatively, meter actual use, and obtain another reservation before exceeding the allocation; otherwise stop at a safe boundary. An unbounded-cost operation cannot enter a bounded profile.

Settlement is an atomic reservation-to-actual-use transfer, releasing only verified unused capacity. Spend/CPU charges remain in their original window; concurrent slots release on confirmed cessation. Storage stays charged while retained. Work spanning windows must reserve applicable capacity for each window or cease at the boundary. Clock uncertainty cannot advance the window or revive an expired grant. Reservation expiry alone cannot refund capacity if effects may still happen: first fence late execution, or retain the reservation until reconciliation. Durable operation IDs and idempotency keys prevent replayed admissions/settlements from duplicating effects or refunds. When a remote service lacks idempotency, do not blindly retry an ambiguous request; retain its reservation and query/reconcile its outcome. Any accepted metering overshoot must be explicitly bounded and separately reserved within the enclosing loss limit; this manual model assumes zero unreserved overshoot.

| Manual trace | Result under the proposed rules |
|---|---|
| B writes permitted code; C reads its snapshot, reserves 30 CPU-minutes/$3, runs tests and uploads structured results to the private task object. | **Permit.** Settlement of 24 CPU-minutes/$2.40 releases 6/$0.60 at all enclosing counters. Draft creation does not approve release. |
| C requests repository S, a workflow write, production API call, broader credential or child D. | **Reject.** Each fails an inherited scope or delegation predicate even if the tool's service identity could do it. |
| **Variant:** two children each have a 40-minute grant and simultaneously request 35 CPU-minutes under B's 60-minute remaining budget. | **Reject at least one**; neither exceeds its individual ceiling, but 70 exceeds their parent. With two 30-minute reservations, both fit; a third concurrent job fails G0's two-slot limit. |
| Independent G0 and G9 each reserve 80 CPU-minutes under valid 100-minute local limits. | **Reject the second** against the service's 150-minute window. Genuine new grants do not waive the service bound. Two $8 roots similarly exceed H's $15 limit; completed roots remain charged. A fresh-window sequence of four independent 40-minute roots admits three (120) and denies the fourth (160 > 150). |
| A renames B, exchanges its token, reparents C under G9, retries a timed-out spend, or restores yesterday's ledger snapshot. | **Reject the reset.** Immutable causal/dependency records, service-assigned scopes, durable reservations and ledger recovery preserve consumption. Explicitly authorized future work under G9 is possible, but cannot erase prior charges. |
| **Variant:** B independently holds private-read and public-write grants; it reads source then writes publicly. C can write shared object names. | **Reject the composition.** Treat outputs/state of the same compromise unit as potentially derived from its sensitive reads. Use private-only outputs, physically/logically separated workers without cross-access, restricted externally generated output formats, or independently authorized declassification. Caller labels and arbitrary semantic DLP cannot prove innocence. Metadata receives the same release constraints. |
| **Variant:** B creates a change; C separately gets valid review authority; a routine gate sees two account names and accepts. | **Reject the separation claim.** Creator/delegation/control lineage disqualifies C for required independent acceptance despite individually valid write/review rights. A genuinely independent reviewer using protected evidence may accept; its new release grant records that decision. |

The last two traces are qualitative aggregate effects. They require shared policy/history across relevant grants and compromise units, not only per-call ACLs. Intentional collaboration/declassification must explicitly authorize the cross-scope flow. This model does not claim to detect all semantic derivation or covert channels.

### Gaps

No additional architecture decision is needed for concurrency or separate roots. Particular services must supply supported metering, idempotency, fencing and receiver evidence; unavailable mechanisms require narrower operations or withholding the associated bound. Those are implementation qualifications, not an invitation to silently reset budgets.

## 3. What survives revocation, and what must downstream packages represent?

### Takeaway

Revocation closes future use of the withdrawn grant and its dependent derivations within a declared bound. Termination, credential invalidation, queued-work cancellation and retained-state handling require separate enforcement and evidence; completed effects remain historical facts.

### Cited Findings

- **FACT:** Cline reports an npm credential remained active after removal of the vulnerable workflow and an ineffective revocation attempt; publication followed. This is a maintainer investigation, not independent proof of all forensic conclusions. [C-S16, February 24, 2026 postmortem](https://cline.bot/blog/post-mortem-unauthorized-cline-cli-npm).
- **FACT:** RFC 8693 supplies no automatic exchanged-token revocation linkage. NIST IR 8587 separately addresses token verification, scope/lifetime and revocation; it is final implementation guidance, not a complete agent-authorization standard. [E-S10/F-S09 §2.1](https://www.rfc-editor.org/rfc/rfc8693.html); [RP-S24, final September 15, 2026, §§5.2–5.3.1](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8587.pdf).
- **FACT:** NIST SC-24 and AU-5 address known failure states and responses to audit failure. This package uses the inspected Rev. 5 PDF, not an asserted full comparison with catalog 5.2.0. [E-S15](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf).

### Inferences, cessation contract and downstream interface

**Revocation contract.** The issuer records an immutable revocation event/epoch and prevents renewal or issuance dependent on the revoked grant. Every resource checks current grant status or a bounded lease at effect admission; long-running work renews/checks at declared checkpoints. Descendants retain dependency on ancestors even when credentials are exchanged. Fencing prevents a delayed worker from committing under an obsolete epoch. Cached decisions obey the same freshness/lease bound; stale caches cannot refresh themselves or grant new authority. Revoking G1 closes G1/G2 future authority but does not revoke an unrelated G9; shared data restrictions, budgets and causal evidence still bind both. A response owner may separately revoke G9 or its issuer when the compromise scope warrants it.

A later genuinely new recovery mandate can authorize resumed work after independent reassessment of identity, state, losses and remaining budgets. It retains links to revoked history and cannot silently revive old tokens/jobs. Revocation is not a permanent prohibition on legitimate reauthorization.

| Manual revocation/termination trace | Required disposition and surviving state |
|---|---|
| At minute 12, G0 is revoked while C's job is queued. | Queue marks cancellation, but dequeue and receiver also validate epoch/status. Delayed delivery is denied. Release reservation only after fencing proves the job cannot execute. |
| C is already executing; next action is a broker API call. | Deny that call using current status. Interrupt compute at its declared checkpoint/lease limit; settle observed use. A transaction already committed before the relevant revocation boundary is a completed effect, not erased work. |
| C is partitioned with a five-minute lease and 5 CPU-minutes reserved. | **Illustrative choice:** allow only that preauthorized bounded offline compute; no remote side effect without a fresh receiver decision. Lease expiry stops work; independent local supervisor/time enforcement is trusted. Immediate global cessation is not claimed. Profiles needing a shorter bound must change leases or disallow offline work. |
| Partition prevents the authority check for a new consequential action. | Deny new effect. Availability may decrease; failure cannot create new authority. Explicit safe completion of an admitted atomic operation requires reserved cost and declared commit/abort semantics. |
| A's process is killed while B, C and tokens remain. | Parent termination alone proves only parent cessation. Supervisor coordinates descendants/queues; issuers/resources separately revoke credentials/grants. A still-valid token can remain usable until those mechanisms act or it expires. |
| G0 is revoked while persistent state/caches, credentials and a PR from the open-PR variant remain. | Deny future grant use; quarantine unsafe executable imports and withdraw queued triggers. Retained private artifacts/evidence keep separate ACL/retention rules. Revoke issued tokens at actual audiences; delete local copies as an additional measure. Completed PRs/writes require separately authorized remediation. |
| A prior disclosure or deployment completed. | Revocation cannot undo disclosure or execution. Record residual loss, stop further effects, and assess rollback/compensation under separate authority. Do not refund consumed resources merely because the task was cancelled. |

**Actual propagation evidence.** A request to cancel is not a cessation receipt. Required evidence links grant/credential inventory and revocation epochs to queue fencing, worker/supervisor status, resource-side denials, outstanding-lease expiry, settled reservations and state quarantine. Exercise revoked credentials against each actual audience, including exchanged tokens, sessions and cached authorization decisions. Record last accepted effect, first observed rejection, in-flight residuals, clock uncertainty and inaccessible receivers. An allowed control proves the route/observer functions. For executor compromise, use protected supervisor/resource observers beyond that executor; an authentic transcript of its false report is insufficient. [RI-S13](https://metr.org/blog/2026-08-26-openai-hugging-face-incident-investigation/). These are deployment evidence obligations, **not measurements performed here**. Unknown propagation means the corresponding cessation claim is withheld or the route disabled.

**Authorization locations.** I checks sponsor/issuer entitlement and attenuation; dispatcher/queue checks binding and reservation; OS/storage enforces local reads/writes/execution and persistence; MCP adapter/broker validates nested resolved operations; resource receiver enforces actual audience/target and freshness; repository/CI/CD gates protect triggering and consequential acceptance. Network enforcement closes alternate routes. No individual location substitutes for all others. A remote service without native task semantics needs an unavoidable gateway plus credentials/network restrictions that prevent bypass.

**Minimal records** are logical fields, not a mandated wire protocol; use protected references instead of copying sensitive material. Do not store raw credentials, full prompts or hidden reasoning.

| Record | Required content |
|---|---|
| Grant | ID/issuer; sponsor, workload/session binding; parent/dependency IDs or independent-new-authorization reference; task mandate; operations/resources/recipients/data constraints; validity/revocation epoch; delegation depth/fan-out; budget-scope references; policy/effective configuration; required approval/trace conditions. |
| Decision | Durable operation/idempotency ID; selected grant lineage; authenticated actor; requested and resolved action/object/version/target/parameters; relevant history and policy versions; approval/evidence references; budget reservations/lease/fence; permit/deny reason, validity and enforcing point. |
| Effect | Decision/operation/grant/job IDs; observer identity and compromise independence; actual object/target/action; acceptance/commit/outcome and ordering/time; actual costs and settlement; cancellation/expiry/fence status; state/credential references; missing or contradictory observations. |

**Trusted base and limits.** This model assumes protected issuer/policy administrators, authentic identities and resource resolution, enforcement platforms and time/lease mechanisms, durable accounting, receivers/gateways, independent required observers and recovery custody. The workload cannot rewrite these. Simultaneous compromise of that trusted base, arbitrary semantic safety and covert-channel freedom are outside the claim. Missing mediation cannot be repaired by adding an audit field.

**Handoff to D/E.** D needs one applicability predicate that makes every relied-on limit mandatory at the baseline, with stronger profiles changing adversary, consistency, bounds or evidence. E needs one accountable owner per decision: D2 grant semantics/revocation; resource owner budget scope/limit; D4 scheduling/accounting/state and execution; D1 data-release policy; D5 route/recipient enforcement; D7 acceptance; D8 independent evidence and coordinated cessation/recovery. The workflow owner inventories joins. These are ownership proposals, not a domain-count verdict.

**Testable invariants for downstream schema:** (1) every derived grant is conjunctively narrower; (2) every protected effect has a current bound decision; (3) aggregate reservations plus use obey every applicable scope across roots; (4) replay/reparent/restart cannot duplicate effects, refunds or reset history; (5) separation/recipient constraints survive grant composition; (6) revoked dependencies deny future use within the declared bound; (7) termination evidence is distinct from authority/state closure; (8) every claimed effect/cessation has a surviving observer and explicit gaps. Store adversary/trusted base, policy owner/input, enforcer, evidence producer/consumer, failure and recovery semantics, invalidating changes and residual effects with each claimed property.

### Gaps and freeze disposition

**Architecture decision: ready for integration challenge.** No remaining architecture-changing issue is deferred to runtime testing. Deployment-specific lease durations, permissible residual costs and propagation measurements remain necessary before asserting implementation conformance. They cannot weaken these semantics. If B/C or the composed adversarial pass identifies an incompatible acceptance, execution or information-flow assumption, reopen that specific rule before freeze; do not expand the evidence census.
