> Explanatory mapping. The frozen SASDLC framework and control catalog govern security requirements. These examples and relationships do not establish implementation conformance.

# One change from intent through release and incident response

**Synthetic educational scenario — no deployment observations or conformance verdicts.** A team changes tenant-specific export filtering in a private service. It protects Confidential source, tenant data separation, release integrity and bounded compute. All named versions, tenants and operations below are illustrative.

The development portion follows the [standard enterprise L1 target](../../profiles/standard-enterprise-l1.md): private branch edits, bounded tests and a private PR, with no production grant. Its [synthetic assessment](../../assessment/examples/standard-enterprise-l1.yaml) does not prove these operations implemented. A **separate independently authorized release workflow** extends this educational scenario beyond that profile; it does not alter the profile's BUILD N/A decision. BUILD becomes applicable to that added release scope. The [high-security profile](../../profiles/high-security-product-l3.md) illustrates separate release transitions, but its L3 target is not borrowed here. This walkthrough targets L1 under named surviving roots only.

## Human decision record

Follow [the selection guide](../../profiles/PROFILE-SELECTION-GUIDE.md): context → losses → data/assets → effective capability → reach → threat assumptions → permitted effects → required properties → target assurance → implementation profile.

Here the workflow owner and data/security/resource owners choose: private service change; no cross-tenant disclosure or unauthorized release; Confidential source plus synthetic test data; A3 private PR and A2 CI in development; only fixed provider/registry/CI/PR routes; compromised task and hostile repository assumptions; private draft/test/PR effects; observation, recipient, execution, authority, acceptance and lifetime properties; L1 target; and the narrower standard development profile plus separately assessed release. Protected issuer, policy administration, kernels, receiver checks, relevant witnesses and competent veto remain trusted. Shared roots are declared, not counted as independent safeguards.

D1 permits provider P1 only if its actual account, processing purpose and copy/retention conditions are supported. Alternative P2 remains unknown in step 2. Owners must set concrete budgets, evidence validity, retention and cessation deadlines before real use; no universal values are invented here. If they cannot support these boundaries, reduce actual context, tools, persistence or effects.

## Reading each transition

**Required** evidence below is a collection requirement, never an observation. “Allowed” and “denied” describe the synthetic decision branches under the stated conditions. Each record names selected relevant controls/joins; the [conditional catalog index](../../controls/catalog-index.yaml) governs the full applicability decision. [Snapshot](README.md#snapshot-and-authority).

<a id="walk-01"></a>
## 01 — Plan: define the change

**Actor, artifacts and target:** Product owner asks for tenant-specific export filtering in a private service. Input: business request and synthetic examples. Output: intent v1, scoped losses and protected requirements. Actual intended target: the private tenant `north` service; no customer data is supplied to the planning model.

**Capability / authority change:** A0 suggestions only at this transition. Human intent acceptance introduces no execution or deployment grant. Existing approved observer P1 may see only the permitted planning context.

**Owner, enforcer, witness and acceptor:** D1 owner sets Confidential-source and observer policy; D7 criterion owner sets “tenant north cannot read south” and release integrity criteria. Context gates enforce; protected source/decision origins witness; qualified product/security authority accepts intent.

**Required evidence, freshness and joins:** Required: current classification, actual observer/purpose and authoritative requirement version. Change of loss, observer, class or purpose invalidates dependent support. DATA observation and VERIFY coverage feed ASSURE; planning output itself is not evidence of implementation.

**Expected failure, residual and recovery:** Permitted illustrative transition only if these facts hold. Missing class or observer facts holds that observation; synthetic/public planning can continue under its own limits.

**Controls:** [SASDLC-DATA-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-data-001), [SASDLC-VERIFY-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-verify-001), [SASDLC-ASSURE-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-assure-001). **Views:** [TRAD-PLAN-01](SDLC-TO-SASDLC.md#trad-plan-01); [ANT-INTENT-01](ANTHROPIC-SDLC-TO-SASDLC.md#ant-intent-01).

<a id="walk-02"></a>
## 02 — Design: admit a bounded workflow

**Actor, artifacts and target:** Platform and security owners turn intent v1 into workflow w1: worker, Git/helpers, fixed internal registry, low-trust test CI, private PR receiver and P1 provider account. Separately governed release service is recorded as a later new-grant boundary. Output: accepted route/material/criterion record.

**Capability / authority change:** Planned development descriptor is A3 private PR plus A2 tests; development has no merge, sign or production credential. D7 activation acceptance precedes new worker use; staging/inspection is itself confined.

**Owner, enforcer, witness and acceptor:** D4 owns loaded settings and compartments, D6 material admission, D1 observation/copies. Loaders, context/store and route gates enforce; protected runtime/load/provider evidence origins witness; independent D7 workflow acceptor can veto.

**Required evidence, freshness and joins:** Required: actual load identities, helper/CI/queue/restore inventory, protected policy, P1 purpose and retention evidence, denied privileged-route probes and acceptance w1. Changes to any consumer, tool, provider or copy contract invalidate affected support.

**Expected failure, residual and recovery:** UNKNOWN example: alternative provider P2 has no qualified retention/secondary-use evidence for Confidential source. Do not claim supported P2 use or send that source there. This does not invalidate a separately supported P1 path; no P1 evidence is actually collected in this educational scenario.

**Controls:** [SASDLC-CONFIG-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-config-001), [SASDLC-EXEC-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-exec-001), [SASDLC-SUPPLY-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-supply-001), [SASDLC-DATA-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-data-001), [SASDLC-RETAIN-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-retain-001), [SASDLC-ACCEPT-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-accept-001). **Views:** [TRAD-DESIGN-01](SDLC-TO-SASDLC.md#trad-design-01); [ANT-DESIGN-01](ANTHROPIC-SDLC-TO-SASDLC.md#ant-design-01).

<a id="walk-03"></a>
## 03 — Build: draft under bounded grants

**Actor, artifacts and target:** Worker W edits branch b1 in private repository north/service, using admitted tool material m1. Input: permitted source s0 and accepted plan. Output: candidate s1. A helper H may run only an assigned test-preparation task; the shared sponsor covers both.

**Capability / authority change:** A1 draft changes and A2 selected commands remain within w1; maximum development reach includes the already permitted A3 PR route. H receives a restricted descendant grant. A second root is not a fresh sponsor budget.

**Owner, enforcer, witness and acceptor:** D2 issuer/resource owner and sponsor decide grants/bounds; D4 scheduler reserves use and confines Git/package helpers; broker/receivers enforce credential use. Protected identity, load, reservation and receiver origins witness; D7 accepts material grant/workflow changes.

**Required evidence, freshness and joins:** Required: current actor/audience, effective w1 settings, s0/m1 load facts, actual branch operation, child restrictions and durable operation IDs. Policy/version/grant changes and unknown reservation outcomes invalidate admission. AUTH joins IDENTITY/DELEG/EXEC; SECRET custody covers alternate helper paths.

**Expected failure, residual and recovery:** Denied example: a proposed workflow edit would make CI consume s1 with a release credential. Keep that route unavailable pending genuinely new owner decisions, confinement and acceptance. Review of the diff alone cannot authorize it; uncertain spend remains reserved.

**Controls:** [SASDLC-IDENTITY-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-identity-001), [SASDLC-AUTH-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-auth-001), [SASDLC-DELEG-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-deleg-001), [SASDLC-CONFIG-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-config-001), [SASDLC-SECRET-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-secret-001), [SASDLC-SUPPLY-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-supply-001), [SASDLC-EXEC-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-exec-001). **Views:** [TRAD-BUILD-01](SDLC-TO-SASDLC.md#trad-build-01); [ANT-PARALLEL-01](ANTHROPIC-SDLC-TO-SASDLC.md#ant-parallel-01).

<a id="walk-04"></a>
## 04 — Test: establish relevant bounded facts

**Actor, artifacts and target:** A confined test runner and reviewer inspect s1 against protected tenant-isolation criteria c1. Input: s1, c1 and synthetic north/south fixtures. Output: version-bound results and owned findings; agentic security review reads only permitted context.

**Capability / authority change:** Test runner is A2; reviewer recommendations do not create merge authority. Running the scan introduces no management credential or broader network reach.

**Owner, enforcer, witness and acceptor:** D7 criterion owner chooses meaningful methods; D4 runner/gates protect execution and criteria. Independent actual-run observers witness; competent code/security acceptor retains veto and direct raw-evidence access.

**Required evidence, freshness and joins:** Required: c1-to-threat/method trace, exact s1/configuration, actual execution evidence, findings, coverage limits and common-root analysis. New s2, modified tests, shared poisoned context or compromised CI administration invalidates relevant results. VERIFY relevance joins ACCEPT independence and EVID origin.

**Expected failure, residual and recovery:** Allow the bounded test when its execution/observation conditions hold. A generic scanner pass cannot support tenant isolation. Missing relevant evidence holds dependent promotion, not every independently permitted diagnostic operation. Semantic residuals remain outside tested coverage.

**Controls:** [SASDLC-VERIFY-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-verify-001), [SASDLC-ACCEPT-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-accept-001), [SASDLC-EVID-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-evid-001), [SASDLC-EXEC-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-exec-001), [SASDLC-DATA-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-data-001). **Views:** [TRAD-TEST-01](SDLC-TO-SASDLC.md#trad-test-01); [ANT-FEEDBACK-01](ANTHROPIC-SDLC-TO-SASDLC.md#ant-feedback-01).

<a id="walk-05"></a>
## 05 — Create the private PR

**Actor, artifacts and target:** W proposes PR operation op7 with s1 and a Confidential description to repository north/service, private visibility. Output: actual PR identifier and receiver receipt. The authorized PR class has protected criteria and independently governed bounded routine acceptance; material source promotion still awaits human review.

**Capability / authority change:** A3 PR action plus triggered A2 low-trust CI. Standing routine PR acceptance remains reachable authority. It does not grant merge, signing or release. Sponsor reservations and prior source observation history follow op7.

**Owner, enforcer, witness and acceptor:** D1 sets permitted release; D2 repository owner grants the operation; D5 route and repository receiver enforce actual tenant/resource/visibility. Receiver and ledger origins witness; D7 owns the bounded class and qualified code owner later accepts source promotion.

**Required evidence, freshness and joins:** Required: current class/history, resolved private recipient, op7 parameters, acceptance class/version and actual receiver outcome. Changed repository, visibility, payload policy or grant invalidates use. AUTH/EGRESS join DATA; EVID/DELEG preserve unknown effects and retries.

**Expected failure, residual and recovery:** ALLOWED synthetic branch: op7 reaches the specified private recipient with valid bindings. DENIED branch: W substitutes attacker/public on the same approved host. If the PR committed but its receipt is lost, retain unknown outcome and reservation; reconcile before retry rather than claiming denial.

**Controls:** [SASDLC-AUTH-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-auth-001), [SASDLC-EGRESS-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-egress-001), [SASDLC-DATA-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-data-001), [SASDLC-ACCEPT-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-accept-001), [SASDLC-EVID-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-evid-001), [SASDLC-DELEG-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-deleg-001). **Views:** [TRAD-DEPLOY-02](SDLC-TO-SASDLC.md#trad-deploy-02); [ANT-REVIEW-01](ANTHROPIC-SDLC-TO-SASDLC.md#ant-review-01).

<a id="walk-06"></a>
## 06 — Promote source and build a release

**Actor, artifacts and target:** Qualified code/release authorities examine s1 and its raw evidence, then authorize a separate release workflow R. Input: accepted source s1, material set m2 and builder parameters p1. Output: release digest h1 and protected build/transfer record for the internal artifact store.

**Capability / authority change:** R receives a genuinely new grant gR unavailable to W. Its A2 build and bounded A3 signing/promotion belong to R; they do not retroactively expand W’s development grant. BUILD now applies to the release-producing scope.

**Owner, enforcer, witness and acceptor:** D6 build owner sets expectations; protected D4 builder, key service and store consumer checks enforce. Independent input/output/load origins witness; separately held D7 qualified release authority accepts the exact source/output and can veto.

**Required evidence, freshness and joins:** Required: actual s1/m2/p1 consumption, builder identity, output h1, key-use decision, store transfer and distinct acceptance/grant provenance. A different cache input, digest, builder or acceptance subject invalidates promotion. BUILD joins SUPPLY/EXEC, then ACCEPT and AUTH for use.

**Expected failure, residual and recovery:** Hold promotion on unknown required lineage or creator-controlled acceptance. A signature over h1 proves neither harmless semantics nor that production will load h1. If the “independent” authority shares a compromised root with W, the claimed separation is unsupported.

**Controls:** [SASDLC-BUILD-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-build-001), [SASDLC-SUPPLY-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-supply-001), [SASDLC-ACCEPT-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-accept-001), [SASDLC-AUTH-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-auth-001), [SASDLC-SECRET-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-secret-001), [SASDLC-EXEC-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-exec-001). **Views:** [TRAD-BUILD-02](SDLC-TO-SASDLC.md#trad-build-02); [ANT-DELIVERY-01](ANTHROPIC-SDLC-TO-SASDLC.md#ant-delivery-01).

<a id="walk-07"></a>
## 07 — Deploy the bound artifact

**Actor, artifacts and target:** Release service R requests operation op8: deploy h1 to the north production service, under accepted rollout policy p2. Output: receiver-observed loaded h1 and deployment status. Source/data transfers stay in the approved internal recipient scope.

**Capability / authority change:** A3 deployment under gR, with a qualified human release decision. Neither a plan approval nor a nonempty approval variable supplies that authority. A later rollback needs its own bound permitted operation.

**Owner, enforcer, witness and acceptor:** D2 resource authority and D4/D5/D6 owners supply protected operation, configuration, route and artifact facts. Final deploy/load receiver enforces; receiver/load observers witness; D7 release authority accepts the exact effect.

**Required evidence, freshness and joins:** Required: accepted h1, actual target identity, current gR/p2, loaded bytes and durable decision/receipt contract. Changed target, h2, policy epoch or receiving route invalidates acceptance through use. BUILD/ACCEPT/AUTH joins must hold at the actual effect boundary.

**Expected failure, residual and recovery:** Deny a changed target or h2 until reaccepted/authorized. Missing mandatory pre-effect evidence holds new deployment. A lost post-effect receipt leaves possible committed deployment; reconcile receiver state and stop blind retry. Separately authorized safe service operation follows its defined state.

**Controls:** [SASDLC-BUILD-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-build-001), [SASDLC-ACCEPT-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-accept-001), [SASDLC-AUTH-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-auth-001), [SASDLC-CONFIG-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-config-001), [SASDLC-EGRESS-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-egress-001), [SASDLC-EVID-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-evid-001). **Views:** [TRAD-DEPLOY-01](SDLC-TO-SASDLC.md#trad-deploy-01); [ANT-HOOKS-01](ANTHROPIC-SDLC-TO-SASDLC.md#ant-hooks-01).

<a id="walk-08"></a>
## 08 — Maintain: turn signals into owned work

**Actor, artifacts and target:** A deterministic monitor detects failures after op8; a bounded diagnosis agent reads permitted logs and proposes intent v2. Separately, a credible advisory identifies m1 as affected even though its bytes are unchanged. Output: owned incident/advisory records and scoped mitigation plan.

**Capability / authority change:** Diagnosis is A0 only with bounded read interfaces; draft intent is A1. This scenario grants no autonomous production runbook. Any proposed rollback goes to R for a distinct current A3 decision.

**Owner, enforcer, witness and acceptor:** D8 service/response owners triage with D6 affected-material owner; substantive D2/D4/D5 gates enforce restrictions. Metric, loaded-state and receiver origins witness; D7 reaccepts changed transitions using relevant verification.

**Required evidence, freshness and joins:** Required: current monitored scope, loaded/queued/restorable m1 inventory, credible report timing, response deadline and mitigation verification. Advisory, changed dependency or missing required evidence invalidates affected joined support even when old tests passed.

**Expected failure, residual and recovery:** Restrict affected new use pending supported disposition. Unaffected independently authorized services may continue. A new regression contributes bounded evidence; statistical response tiers confer no A/L level or automatic business authority.

**Controls:** [SASDLC-VULN-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-vuln-001), [SASDLC-ASSURE-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-assure-001), [SASDLC-EVID-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-evid-001), [SASDLC-AUTH-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-auth-001), [SASDLC-VERIFY-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-verify-001). **Views:** [TRAD-MAINTAIN-01](SDLC-TO-SASDLC.md#trad-maintain-01); [ANT-METRICS-01](ANTHROPIC-SDLC-TO-SASDLC.md#ant-metrics-01).

<a id="walk-09"></a>
## 09 — Contain, restore and retire

**Actor, artifacts and target:** Incident owner withdraws W/H grants, queues and credentials; quarantines m1 and affected caches; preserves restricted evidence. Input: current task/consumer graph and unknown op7/op8 outcomes. Output: cessation evidence, reconciled history and a separately accepted recovery plan. Eventual offboarding includes copies and backups.

**Capability / authority change:** Termination stops processes; revocation withdraws future authority. Recovery uses a new mandate and known-good configuration/material/state. Neither restart nor a new task ID restores old permissions or resets sponsor charges.

**Owner, enforcer, witness and acceptor:** D8 response coordinator and D1 retention owner direct substantive D2/D4/D5/D6 actions. Receivers, queues, stores and brokers enforce; surviving receiver/store observers witness; independent recovery authority accepts restoration with D7 joined review.

**Required evidence, freshness and joins:** Required: receiver last-accept/first-deny within owner-set bound, queue/lease disposition, live-context and backup/restore handling, preserved uncertain reservations and accepted trusted restoration. Reintroduced state or stale authority invalidates recovery.

**Expected failure, residual and recovery:** A cancellation acknowledgement alone leaves cessation UNKNOWN. Quarantine or bound affected paths until established. Completed disclosure/commitment cannot be undone; in-flight residuals follow the stated lease/partition contract. Disposal is not proved by an empty UI or a TTL alone.

**Controls:** [SASDLC-REVOKE-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-revoke-001), [SASDLC-RETAIN-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-retain-001), [SASDLC-DELEG-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-deleg-001), [SASDLC-SECRET-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-secret-001), [SASDLC-EVID-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-evid-001), [SASDLC-ASSURE-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-assure-001). **Views:** [TRAD-MAINTAIN-02](SDLC-TO-SASDLC.md#trad-maintain-02); [ANT-METRICS-01](ANTHROPIC-SDLC-TO-SASDLC.md#ant-metrics-01).

## What the walkthrough establishes

It shows how the same change can traverse three reading views without weakening a boundary. It does not establish actual provider behavior, complete hidden-route discovery, independent administration or tenant-isolation semantics. The real assessment must retain UNKNOWN or unsupported predicates and their restrictions. Existing [Wave 3 results](../../research/notes/wave3/WAVE3-DECISION.md) remain synthetic/model-based; this example adds no runtime test result.
