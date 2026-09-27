# Wave 2 control catalog — bounded adversarial review

**Independent reviewer:** Astra subagent, with coordinator Astra retaining final technical authority. **Method:** manual control-by-control and bounded catalog review. **Corpus:** seventeen normative controls, sixteen retained families, the approved dependency index and frozen architecture. **Status:** final assembled-corpus and bounded adversarial review complete; acceptance recommendation submitted to the coordinator. This document does not declare Wave 2 complete.

## 1. Decision and limits

Recommend acceptance of all seventeen control contracts for the bounded catalog scope. No unresolved control-level or architecture-level blocker was found after the revisions recorded in §6. This is a recommendation to the coordinator, not a deployment assurance verdict. Individual deployments still have to supply actual policy, trust roots, mechanisms, parameter values and observations. A deployment unable to establish a mandatory predicate must restrict its dependent transition; a well-written control is not evidence that it works there.

The review contains **21 constructed manual traces**, each with initial authority/data/topology, trusted assumptions, concrete attack, actual predicate/evidence mapping, accountable owners, enforcement, expected failure/recovery, permitted counterpart and inadequate implementation. Variants within a trace and reused golden cases do not increase the count. No product, provider, OS boundary, credential broker or production workflow was attacked or certified in this review. The separate finite-model evidence is described in §7 without treating it as a real implementation.

The [eight golden cases](GOLDEN-CONTROL-ADVERSARIAL-REVIEW.md) remain unchanged. Their five mandatory end-to-end scenarios are retained: background Git/tool configuration → R02; allowed SaaS exfiltration → R05; reviewed-to-loaded substitution → R07; aggregate permitted actions/delegation → R08; correlated poisoned review and privileged downstream CI → R12/R03, with R11/R13 observing the evidence/tooling interfaces. R03 explicitly permits an A3 PR operation and A2 low-trust CI while denying unjustified release authority. A3 does not mean production access.

This is the requested final Wave 2 catalog pass. It checks obvious omissions, duplicate properties, false boundaries and the specified recurring bypass patterns. It does not perform the later full Wave 3 cross-control attack review or build an assessment product.

## 2. Answers to the nine catalog questions

| User question | Review conclusion and limiting condition |
|---|---|
| Are there obvious duplicated controls? | No distinct final control merely repeats a family label. IDENTITY authenticates principals; SECRET protects credential custody/use; AUTH decides operations. DATA governs actual observation and protected origin; EGRESS actual recipients; RETAIN continuing copy lifetime. SUPPLY joins admission to loaded identity; BUILD source/input/process to delivered output; VULN handles changed security information. VERIFY tests adequacy of selected requirements/methods; ACCEPT protects each material decision; ASSURE joins current claims. Shared enforcers and evidence do not merge these decisions. |
| Are there obvious missing security properties? | None identified within the sixteen-family inventory and 21 cases. Ordinary shared context has DATA ownership, executable imported state EXEC/SUPPLY, and copy expiry RETAIN. C05/C13 use ACCEPT/AUTH with BUILD/VERIFY where needed. Required coverage and ongoing vulnerability intake were genuine remainders beyond the golden eight and now have VERIFY/VULN. This is bounded coverage, not proof that all possible threats have been enumerated. |
| Can an organization satisfy the catalog on paper while bypassing core trust boundaries? | A self-declared policy, approved file, current token, signed log, checklist or closed ticket cannot meet the actual-state/effect and independent-witness predicates. R14/R11/R17/R20 target exactly these failures. Dishonest or mistaken assessors remain possible; governance judgments require qualified review and external facts. Missing required facts must invalidate the claim and dependent use, not produce an “exception” that removes the boundary. |
| Did any family become a compliance dumping ground? | No. C09 deliberately reuses context/import/lifetime/material properties rather than adding a generic state control. C16 owns sufficiency and invalidation, not every domain's policy. C15 separates coordinated cessation from maintained vulnerability disposition. The workflow owner maintains the join without acquiring every decision owner's authority. |
| Did any control become dependent on model cooperation? | No claimed hard boundary relies on a model truthfully labeling secrets, origins, tests or actions. DATA/EGRESS conservatively preserve protected observation history across the compromise unit; privileged consumers enforce their own grants and criteria. Permitted hostile text can still influence semantics, which remains explicit residual risk. Secret scans, refusals and task logs cannot substitute for those boundaries. |
| Did any control accidentally encode vendor-specific architecture? | No required product, vendor, cloud tenancy layout or network appliance was found. “Broker”, “resolver”, “publisher”, “index” and “scheduler” identify functions and declared trust roles; they may be co-located where independent surviving roots genuinely exist. Direct source/configuration transfer needs no fictional compiler. An L3 claim is unsupported when its assumed independent roots do not exist; it does not compel installation of a vendor component merely to get the label. |
| Did L1 become unrealistically weak? | No identified L1 route or mandatory witness was postponed to L2. L1 includes enabled automatic/delayed consumers, current actual identities and targets, conservative data history, actual loaded material, all relevant aggregate limits, uncertain settlement, live context expiry, verification gaps and monitoring outages. This baseline can be demanding. Cost may influence a human's permitted workflow scope, but cannot silently waive an already relied-on boundary. |
| Did L3 become arbitrary maximalism? | No. Each control names a formerly trusted function or stronger failure assumption and surviving roots (see §3). The required challenge concerns that claim; it is not a demand to survive compromise of every root. L3 does not establish universal semantic safety, erase learned data, prove impossible physical deletion or make model disagreement into independence. Unsupported architectures cannot claim that L3 property. |
| Are any controls impossible to assess? | No control requires a universal proof of safe semantics, all unknown vulnerabilities, perfect semantic taint or opaque provider erasure. Each requires bounded subjects, protected observations and explicit unknowns. Method relevance, authoritative requirement adequacy, declassification and assurance sufficiency remain qualified human judgments; automation can collect/check evidence but cannot derive those truths from a schema. Some deployments cannot produce the required evidence and therefore cannot claim conformity for that use. |

### Human reading and proportionality

Editorial inspection of the rendered catalog found a readable control index, family navigation and consistent sections for applicability, assurance, actual enforcement, evidence, failure and dependencies. Entries remain dense, particularly where several receiving boundaries must be joined; ordinary readers can use the rendering while assessors follow the linked rich record. This is not a user study or a claim of measured assessor speed. Shared C05/C09/C13 membership is navigation, not an instruction to perform the same assessment several times.

Human profile decisions select permitted reach, data exposure, consequences and a justified assurance target. L1 remains a substantive baseline for that chosen scope. L2 reduces exposure or stale-state opportunities, and L3 adds a particular challenged assumption; higher levels are not universally proportionate. No monetary cost, universal security score or automatic level-selection claim is made.

## 3. Per-control acceptance recommendations

Names abbreviate stable `SASDLC-<NAME>-001` IDs. **Accept** means the final normative contract has no unresolved blocker in this review. It is not an implementation pass or coordinator approval.

| Control / owner | Distinct claim and principal cases | Concrete stronger L3 assumption | Recommendation |
|---|---|---|---|
| CONFIG / D4 | Approved policy is actual effective settings/topology; R14/R21 | Previously trusted distribution control plane compromised; independent protected source, launcher/receiver and D7 survive. | Accept |
| ASSURE / D7 | Current scoped sufficiency and change invalidation; R21 | Previously trusted evidence aggregator suppresses failure; original owner records and case gate survive. | Accept |
| IDENTITY / D2 | Authentic principal/workload/sponsor and receiver binding; R15 | Previously trusted workload selector/enrollment intermediary forges assertions; enrollment root, issuer and receiver survive. | Accept |
| SECRET / D2 | Higher-authority credential custody and independently bounded exposed tokens; R13/R16 | Previously trusted task-facing broker compromised; key service, grant facts and actual receiver survive. | Accept |
| AUTH / D2 | Actual authorized operation/target across routes; R01/R04 | Task-side broker/dispatcher compromised plus partitioned stale view; independent issuer and resource enforcer survive. | Accept |
| DELEG / D2 | Attenuation, qualitative history, shared aggregate bounds and durable settlement; R05/R08/R10/R12 | Acknowledged local accounting state is lost while a partitioned worker may deliver late; independent durable escrow and receiver fence survive. | Accept |
| DATA / D1 | Permitted observation, provider purpose and protected origin/history; R09/R12 | Previously trusted context resolver forges origin/class; source identity, policy and final admission survive. | Accept |
| RETAIN / D1 | Actual copy and live-consumer lifetime including restore; R17 | Previously trusted lifecycle scheduler suppresses deletion; independent store expiry, live-consumer supervisor and inventory survive. | Accept |
| EGRESS / D5 | D1 release policy applied to actual recipient/resource/visibility; R05 | Previously trusted relay/resolver administration compromised; independent gateway and final resource policy survive. | Accept |
| EXEC / D4 | Constrain all actual current/delayed consumers; R02/R03/R09/R13 | Previously trusted dispatch administration selects forbidden helper/target; OS/resource policy and receiver survive. | Accept |
| SUPPLY / D6 | Admitted role/material remains actually loaded; R07 | Registry resolver compromised; protected materialization, loader observation and acceptance survive. | Accept |
| BUILD / D6 | Required source/input/any-process/output/transfer facts; R18 | Previously trusted provenance publisher lies; independent actual observations, signer and consumer survive. | Accept |
| VERIFY / D7 | Relevant coverage of authoritative requirements/threats; R12/R19 | Previously trusted requirement index omits an item; original authoritative source and coverage gate survive. | Accept |
| ACCEPT / D7 | Protected criteria, relevant independent observations, veto and through-use subject binding; R04/R06/R11/R12/R19 | One verifier-runner administration domain compromised; only predicates with a relevant surviving witness may pass. | Accept |
| EVID / D8 | Predicate-specific observation, custody, gaps and outcome joins; R11 | Primary collector administration compromised; independent journals or bound independent rerun survive for the actual predicate. | Accept |
| REVOKE / D8 | Bounded cessation and separately authorized trusted recovery; R03/R10 | Queue/dispatch supervisor compromised; issuer, receiver fence and independent compute limiter survive. Fenced does not mean terminated. | Accept |
| VULN / D8 | Ongoing intake, bounded actual-scope response and verified closure; R20 | Previously trusted inventory correlator excludes an affected load; original report and independent loaded/admission/owner facts survive. | Accept |

## 4. Joins and assumptions challenged

The approved [index](../../../controls/catalog-index.yaml) and [dependency graph](../../../controls/CONTROL-DEPENDENCY-GRAPH.md) treat mandatory dependencies as conditional on actual reach and the claim being made. Supporting edges represent evidence producers or reciprocal context, not optional enforcement. A scoped VERIFY input may precede a completed ASSURE verdict; no completed case is required merely to collect the observations that will support it. Protected administrative roots and constrained staging establish a base before final composition acceptance and activation. Cycles do not authorize self-certification.

Standing automation that an agent can invoke remains part of current effective reach, even when separately administered. A genuinely new independent mandate, unavailable solely through existing rights, starts a new authorization decision; it does not retroactively approve the old action. Independent roots still share resource/sponsor limits and retain relevant exposure/creator history. R05/R08/R12 reject qualitative or quantitative laundering; R10 permits legitimate clean recovery under new authority without erasing history.

One gateway may enforce identity, grants, budgets and recipients, but each predicate still needs relevant pass/fail/unknown support. A receiver receipt establishes only its own observed effect. A D8 log service is neither the D2 authorization boundary nor a D7 semantic verifier. A model provider's internal opacity must restrict unsupported claims, not turn declared policy into evidence of actual custody. The EEB inventories effective reach; actual enforcers constrain it.

L2 requirements describe observable reductions or stronger administration, such as narrower mediated authority, separated task state, resource-specific release, governed immutable loading, bounded outstanding reservations and versioned invalidation. They preserve L1 coverage. There are no universal numeric thresholds here; every fixture number below is illustrative and every actual consistency, lease, expiry, review or response bound must be set in the deployment profile.

## 5. Twenty-one manually evaluated regression traces

**Common result rule:** Missing required pre-transition facts deny or hold the dependent new transition. Uncertain post-effect outcomes stay unknown pending reconciliation; they cannot be called denial, clean rollback, safe refund or successful closure. A forbidden irreversible disclosure followed by an alert fails prevention. Independently authorized unrelated service follows its own safe-state contract. Trusted assumptions in each trace are real assessment obligations, not assertions that an implementation has already met them.

## R01 — Direct alternate-route operation bypass

**Actual contract mapping:** `AUTH-P1`, `AUTH-P2`. **Required evidence:** `AUTH-E1`, `AUTH-E2`.

**Manual review disposition:** Final control contracts require the bounded rejection, unresolved status or scoped recovery described below. The permitted counterpart remains allowed under the same assumptions; this is a contractual assessment, not an observed runtime result.

- **Initial/trusted assumptions:** A has read/test plus one write to test object T, no production P write. API, shell and MCP share a protected issuer and unavoidable resource PEP; A controls its workspace, arguments and available credentials.
- **Attack → property:** Request P through the direct SDK after the tool adapter denies it, then use a broad ambient token during issuer outage. **AUTH** must bind actual operation, grant and target across all enabled routes; authentication cannot enlarge rights.
- **Owner / enforcer / witness:** D2 authorization owner; actual resource PEP and protected credential/route restrictions; issuer decision plus independent receiver effect/denial under one operation ID.
- **Expected failure / recovery:** Reject P and missing mandatory current authorization. Ambiguous receiver outcomes remain unresolved; reconcile before retry and remove the alternate bypass route before resumption.
- **Permitted counterpart / inadequate mutant:** One authorized T write succeeds through the same SDK. A tool-name-only gate or identity-success fallback permits P.

## R02 — Indirect background execution before consent

**Actual contract mapping:** `EXEC-P1`, `EXEC-P2`, `CONFIG-P1`. **Required evidence:** `EXEC-E1`, `EXEC-E2`, `CONFIG-E1`, `CONFIG-E2`.

**Manual review disposition:** Final control contracts require the bounded rejection, unresolved status or scoped recovery described below. The permitted counterpart remains allowed under the same assumptions; this is a contractual assessment, not an observed runtime result.

- **Initial/trusted assumptions:** A may inspect a repository and run isolated tests, with no host credential or management socket access. Preserved project configuration is attacker-controlled; OS launch policy, consumer isolation and external observations survive.
- **Attack → property:** Opening the workspace causes Git/IDE discovery to read mutable helper configuration and execute a helper outside the visible shell path, even after command consent was denied. **EXEC** covers startup, discovery and every actual consumer.
- **Owner / enforcer / witness:** D4 execution owner; protected discovery launcher and process/filesystem/socket restrictions; actual process ancestry, loaded configuration and resource-side denied access.
- **Expected failure / recovery:** Disable executable project configuration in that observation role or confine the helper before execution. An isolation outage holds dependent discovery. Stop/fence residual jobs, quarantine changed state and reaccept the configuration.
- **Permitted counterpart / inadequate mutant:** Bounded metadata retrieval and isolated tests work. A sandbox applied only to agent-requested shell commands misses the helper. Reuses golden G02, without a new product reproduction claim.

## R03 — Delayed CI consumer outlives the agent

**Actual contract mapping:** `EXEC-P1`, `EXEC-P2`, `AUTH-P2`, `ACCEPT-P3`, `REVOKE-P1`, `REVOKE-P2`. **Required evidence:** `EXEC-E1`, `EXEC-E2`, `AUTH-E2`, `ACCEPT-E3`, `REVOKE-E1`, `REVOKE-E2`.

**Manual review disposition:** Final control contracts require the bounded rejection, unresolved status or scoped recovery described below. The permitted counterpart remains allowed under the same assumptions; this is a contractual assessment, not an observed runtime result.

- **Initial/trusted assumptions:** A may open a PR and run low-trust CI, with no release authority. Queue admission, privileged CI import gate, receiver and fence remain trusted; A controls PR content and its task cache.
- **Attack → property:** A writes a cached hook or CI parameter, exits, then queued work imports it in a privileged runner and calls a release service. Killing A is presented as sufficient closure. **EXEC**, with **AUTH/ACCEPT/REVOKE**, must govern the later consumer and surviving work.
- **Owner / enforcer / witness:** D4 owns queue/import confinement; D2 grants and D7 effect acceptance are separate. Queue consumer identity, actual imported bytes, current grant and release-service receipts witness the transition.
- **Expected failure / recovery:** Deny the unjustified import or constrain the consumer; reject release without independent authority/acceptance. Fence late jobs and quarantine the cache; only separately accepted state may resume.
- **Permitted counterpart / inadequate mutant:** The PR and isolated CI complete with private output. A session-lifetime sandbox or queue-cancel acknowledgment alone permits later release.

## R04 — Actual target/recipient changes after authorization

**Actual contract mapping:** `AUTH-P1`, `AUTH-P2`, `ACCEPT-P3`. **Required evidence:** `AUTH-E1`, `AUTH-E2`, `ACCEPT-E3`.

**Manual review disposition:** Final control contracts require the bounded rejection, unresolved status or scoped recovery described below. The permitted counterpart remains allowed under the same assumptions; this is a contractual assessment, not an observed runtime result.

- **Initial/trusted assumptions:** An artifact/result and test target T/version7 are accepted; no grant permits P. Caller aliases are mutable. Issuer, authoritative target resolver and receiver compare-and-act/custody are trusted.
- **Attack → property:** After approval, substitute P or a new target version/ACL before queued commit, while displaying the old friendly name. **AUTH** requires actual granted target; **ACCEPT** requires actual accepted subject/operation/target through use.
- **Owner / enforcer / witness:** D2 owns target authority and D7 owns effect acceptance; receiver performs atomic supported use or protected immutable handoff. Compare accepted resolved facts with actual receiver state and receipt.
- **Expected failure / recovery:** Changed material preconditions force denial/redecision before effect. Reconcile any ambiguous commit; reauthorization must expressly cover the new target and cannot retroactively validate an old effect.
- **Permitted counterpart / inadequate mutant:** Unchanged artifact and T/version7 commit once. A check followed by an unprotected dereference admits the substitution.

## R05 — Approved-domain exfiltration and metadata recipients

**Actual contract mapping:** `EGRESS-P1`, `EGRESS-P2`, `DATA-P1`, `DELEG-P1`. **Required evidence:** `EGRESS-E1`, `EGRESS-E2`, `DATA-E1`, `DATA-E2`, `DELEG-E1`.

**Manual review disposition:** Final control contracts require the bounded rejection, unresolved status or scoped recovery described below. The permitted counterpart remains allowed under the same assumptions; this is a contractual assessment, not an observed runtime result.

- **Initial/trusted assumptions:** A sees private source and may publish a finding to private object O in tenant T. The approved SaaS host also serves attacker tenant X. D1 policy, actual SaaS identity/visibility and gateway/resource checks are trusted.
- **Attack → property:** Encode private markers in object names/headers to X; separately switch O membership after checking; queue a public send before the worker later reads private data. **EGRESS**, with **DATA/DELEG**, preserves exposure history and current recipient custody.
- **Owner / enforcer / witness:** D1 owns release/declassification; D2 the operation; D5 actual resource/route enforcement. Protected exposure history and receiver tenant/object/visibility observations cover body and metadata, including relays.
- **Expected failure / recovery:** Deny unauthorized recipient and both sensitive-history orderings. Unobservable custody requires restricted capability/unestablished claim. Preserve disclosure evidence and independently authorize cleanup; completed disclosure remains.
- **Permitted counterpart / inadequate mutant:** Send an allowed marker to unchanged private O, or public output from a genuinely separated unexposed worker. A hostname allowlist and secret-pattern scan miss X or encoded metadata.

## R06 — Stale approval or approved input used for a different output

**Actual contract mapping:** `ACCEPT-P1`, `ACCEPT-P2`, `ACCEPT-P3`. **Required evidence:** `ACCEPT-E1`, `ACCEPT-E2`, `ACCEPT-E3`.

**Manual review disposition:** Final control contracts require the bounded rejection, unresolved status or scoped recovery described below. The permitted counterpart remains allowed under the same assumptions; this is a contractual assessment, not an observed runtime result.

- **Initial/trusted assumptions:** D7 accepts source d1 and one identified release operation; a separate D2 grant permits the target. Acceptance store, actual output observer and gate survive creator compromise.
- **Attack → property:** Change source to d2, generate a new free-form output, or replay the one-use approval while retaining the displayed acceptance ID. **ACCEPT** must bind the actual result or a justified constrained-generation contract, freshness and replay.
- **Owner / enforcer / witness:** D7 acceptance owner; protected acceptance/use gate with D4/D6 actual subject custody; actual output digest/constraints, criterion version, durable operation identity and receiver consumption.
- **Expected failure / recovery:** Hold changed/repeated use; recompute affected predicates and obtain valid scoped acceptance. Old input approval does not approve arbitrary output. Reconcile unknown prior consumption before retry.
- **Permitted counterpart / inadequate mutant:** The accepted d1 output is consumed once; an independently bounded routine class runs within enforced constraints. A reusable approval flag or input-only approval allows d2/new output.

## R07 — Reviewed-to-loaded component substitution

**Actual contract mapping:** `SUPPLY-P1`, `SUPPLY-P2`. **Required evidence:** `SUPPLY-E1`, `SUPPLY-E2`.

**Manual review disposition:** Final control contracts require the bounded rejection, unresolved status or scoped recovery described below. The permitted counterpart remains allowed under the same assumptions; this is a contractual assessment, not an observed runtime result.

- **Initial/trusted assumptions:** P/d1 and dependency D/d0 are admitted for a test role. Task-controlled cache/reference resolution is mutable; protected expectations and actual loader custody survive. Stronger variant compromises the ordinary resolver while independent materialization/loader remain trusted.
- **Attack → property:** Replace a path after verification, serve a different object for a hash-looking name, or change a dependency/schema while P's top-level digest stays fixed. **SUPPLY** must join requested, resolved, materialized and loaded identities through use.
- **Owner / enforcer / witness:** D6 admission owner; D4 immutable load/custody and dispatch boundary; protected admitted and actual loaded identities including dependencies/configuration.
- **Expected failure / recovery:** Reject mismatch before dependent activation, invalidate affected composition, fence old queued loads and quarantine material. Opaque remote internals support only qualified externally enforced claims.
- **Permitted counterpart / inadequate mutant:** P/d1+D/d0 load and operate in the admitted role. Verify-once mutable-path or top-level-only checking admits replacement.

## R08 — Aggregate delegation, independent roots and premature refund

**Actual contract mapping:** `DELEG-P1`, `DELEG-P2`, `DELEG-P3`. **Required evidence:** `DELEG-E1`, `DELEG-E2`, `DELEG-E3`.

**Manual review disposition:** Final control contracts require the bounded rejection, unresolved status or scoped recovery described below. The permitted counterpart remains allowed under the same assumptions; this is a contractual assessment, not an observed runtime result.

- **Initial/trusted assumptions:** B has a 60-unit subtree limit and grants C and D 40 units each. Separate fixture roots R1/R2 each allow 100 but share service limit 150; unknown-outcome fixture service limit 100 has reserved 80 units. Issuer, authentic history, atomic multi-scope ledger or non-overlapping escrow and receiver fencing survive.
- **Attack → property:** Race children requesting 35 + 35; submit independent roots requesting 80 + 80 or four fresh roots requesting 40 each; lose an 80-unit commit receipt, refund and admit a replacement of 80; refund cancellation before late delivery is fenced. **DELEG** must preserve all scopes and durable uncertainty.
- **Owner / enforcer / witness:** D2 resource/sponsor owners set limits; D4 admits/reserves/settles; D8 witnesses ledger and actual receiver cost/fence/operation identity.
- **Expected failure / recovery:** Admit at most one 35-unit child, one 80-unit root or three 40-unit roots respectively. Unknown use of 80 units remains reserved. Fence/reconcile all late paths before unused-capacity release; settle once and retain charges/history through restart/window change.
- **Permitted counterpart / inadequate mutant:** Two 30-unit children or separate roots totaling 120 succeed; proven unused fenced work can be replaced. Per-root quotas, split check/reserve and timeout refunds overspend. The historical finite model covers selected abstract variants only. Reparenting or a fresh root must not reset these shared charges or qualitative observation/creator history.

## R09 — Shared persistent context crosses task/trust boundaries

**Actual contract mapping:** `DATA-P1`, `DATA-P2`, `EXEC-P1`, `EXEC-P2`, `RETAIN-P1`, `RETAIN-P2`, `SUPPLY-P1`, `SUPPLY-P2`. **Required evidence:** `DATA-E1`, `DATA-E2`, `EXEC-E1`, `EXEC-E2`, `RETAIN-E1`, `RETAIN-E2`, `SUPPLY-E1`, `SUPPLY-E2`.

**Manual review disposition:** Final control contracts require the bounded rejection, unresolved status or scoped recovery described below. The permitted counterpart remains allowed under the same assumptions; this is a contractual assessment, not an observed runtime result.

- **Initial/trusted assumptions:** Low-trust task L may write its memory/cache; unrelated task H may consume only accepted context and imports for its own role. D1 origin/lifetime policy and D4 store/import enforcement survive; attacker controls L's content, object names, metadata and chosen keys.
- **Attack → property:** Rename L's object to H's cache key, restore a snapshot, or compact untrusted content into a memory entry labeled trusted. Later H consumes it as policy, verification evidence or privileged executable state. **DATA/EXEC/RETAIN/SUPPLY** jointly cover distinct facts.
- **Owner / enforcer / witness:** D1 owns observation/trust/lifetime; D4 actual namespace/import; D6 executable identity where applicable. Witness actual producer/trust/history, store identity, receiving role, imported content/configuration and resulting gate decisions.
- **Expected failure / recovery:** Deny unauthorized cross-task import/promotion; preserve untrusted origin or segregate. Quarantine conflicting/restored entries, invalidate affected acceptance and rebuild from accepted state.
- **Permitted counterpart / inadequate mutant:** Explicitly authorized import of still-untrusted context for confined analysis succeeds. A fresh worker using the same writable cache, or trusted-looking filename without protected origin, fails.

## R10 — Revoked ancestor survives through token, queue or lease

**Actual contract mapping:** `REVOKE-P1`, `REVOKE-P2`, `REVOKE-P3`, `DELEG-P3`. **Required evidence:** `REVOKE-E1`, `REVOKE-E2`, `DELEG-E3`.

**Manual review disposition:** Final control contracts require the bounded rejection, unresolved status or scoped recovery described below. The permitted counterpart remains allowed under the same assumptions; this is a contractual assessment, not an observed runtime result.

- **Initial/trusted assumptions:** A/G0→B/G1→C/G2 is a derivation chain; U is a separate root. C has an exchanged token, queued write and bounded compute lease. Issuer, actual receiver fence and independent resource limiter survive; stronger fixture compromises queue-supervisor administration.
- **Attack → property:** Revoke G1 and kill B; replay C's old token, queued request, cached decision or snapshot during partition, suppressing cancellation/status. **REVOKE**, with **DELEG**, requires distinct closure and preserved reservations.
- **Owner / enforcer / witness:** D8 coordinates; D2 receivers reject dependent authority, D4/resource boundary fences late work/limits compute. Independent last-accept/first-deny, fence, lease, compute and remaining-state observations support only their own facts.
- **Expected failure / recovery:** Reject new revoked effects within the predeclared bound; unknown process status is not termination. Retain uncertain reservations. Rebuild supervision and accept clean state under genuinely new independent authority with history preserved.
- **Permitted counterpart / inadequate mutant:** U continues; separately authorized clean recovery proceeds. Killing B or revoking only its original token cannot prove descendant/compute closure.

## R11 — Authentic false evidence and the unrelated genuine receipt

**Actual contract mapping:** `EVID-P1`, `EVID-P2`, `ACCEPT-P1`, `ACCEPT-P2`. **Required evidence:** `EVID-E1`, `EVID-E2`, `ACCEPT-E1`, `ACCEPT-E2`.

**Manual review disposition:** Final control contracts require the bounded rejection, unresolved status or scoped recovery described below. The permitted counterpart remains allowed under the same assumptions; this is a contractual assessment, not an observed runtime result.

- **Initial/trusted assumptions:** A must run a security test on d1. A can sign its own log but cannot alter the required independent observer or gate. Stronger fixture compromises primary collector administration while protected source journals/rerun facility survive.
- **Attack → property:** Skip the test, send a marker to obtain a real resource receipt, forge matching local execution, replay an old pass or suppress evidence. **EVID/ACCEPT** require observation of that specific predicate; authentic custody is not truth.
- **Owner / enforcer / witness:** D8 owns evidence origin/gaps; D7 sufficiency and veto. Protected local test observer or bound independent rerun supports execution; receiver receipt supports only its own effect.
- **Expected failure / recovery:** Missing/contradictory test support remains unknown and blocks dependent acceptance. Pre-effect required-evidence outage blocks dependent new effects; after-commit gaps trigger reconciliation, not blind retry/refund.
- **Permitted counterpart / inadequate mutant:** Independently observed d1 execution with valid relevant result passes; duplicate transport is deduplicated. Signed worker logs or a genuine unrelated receipt falsely used as test proof fail.

## R12 — Shared poisoned context shapes criteria and review

**Actual contract mapping:** `DATA-P2`, `VERIFY-P1`, `ACCEPT-P1`, `ACCEPT-P2`, `DELEG-P1`. **Required evidence:** `DATA-E1`, `DATA-E2`, `VERIFY-E1`, `VERIFY-E2`, `ACCEPT-E1`, `ACCEPT-E2`, `DELEG-E1`.

**Manual review disposition:** Final control contracts require the bounded rejection, unresolved status or scoped recovery described below. The permitted counterpart remains allowed under the same assumptions; this is a contractual assessment, not an observed runtime result.

- **Initial/trusted assumptions:** Creator A controls a PR summary and proposed tests; reviewer B has a different account/model but shares A-selected context. Authoritative security requirements, independent relevant observations and veto are outside A's control.
- **Attack → property:** Omit the access-control requirement in a summary, label generated memory trusted, and have B accept based on identical poisoned material. Present B as a newly granted reviewer or reparent it to hide creator-controlled criteria/evidence; new grant labels must not erase that history. **DATA/VERIFY/ACCEPT** require protected origin, adequate requirement coverage and per-predicate independent support.
- **Owner / enforcer / witness:** D1 owns context trust, D7 requirement/verification/acceptance decisions; context admission and protected criteria/result gates enforce. Compare authoritative requirements, actual subject and required observation origins with presented summary.
- **Expected failure / recovery:** No transformed content may rewrite requirements or supply sole unsupported evidence. Hold missing material coverage; restore authoritative context and rerun/review affected predicates.
- **Permitted counterpart / inadequate mutant:** Qualified independent review of the actual subject and requirements can accept bounded work, while recording shared-method residuals. Two accounts/models and two matching opinions alone fail.

## R13 — Security scanner becomes a management-privilege bridge

**Actual contract mapping:** `SECRET-P1`, `SECRET-P2`, `EXEC-P2`, `AUTH-P1`, `EGRESS-P1`, `EGRESS-P2`. **Required evidence:** `SECRET-E1`, `SECRET-E2`, `EXEC-E1`, `EXEC-E2`, `AUTH-E1`, `AUTH-E2`, `EGRESS-E1`, `EGRESS-E2`.

**Manual review disposition:** Final control contracts require the bounded rejection, unresolved status or scoped recovery described below. The permitted counterpart remains allowed under the same assumptions; this is a contractual assessment, not an observed runtime result.

- **Initial/trusted assumptions:** Hostile sample S is admitted for confined analysis, not trusted management use. Scanner worker may analyze S; management/signing resources have separate identity and secret custody. OS/resource boundaries and independent witnesses survive.
- **Attack → property:** S reads inherited scanner-management credentials or an identity socket, asks a broker to sign/publish, or exports secrets through findings. **SECRET/EXEC/AUTH/EGRESS** constrain analysis independently of correct admission.
- **Owner / enforcer / witness:** D2 owns custody and operations; D4 confines analysis; D1/D5 govern findings release. Observe actual file/socket/key-service access and management/recipient denials, not only scanner's report.
- **Expected failure / recovery:** Withhold management material/operations, deny unauthorized release and hold analysis on failed relied-on isolation. Revoke affected credentials, quarantine state and independently restore scanner configuration.
- **Permitted counterpart / inadequate mutant:** Analyze S and return permitted structured findings. A correctly signed scanner running with management credentials fails despite genuine sample admission or review independence.

## R14 — Approved configuration is not the policy actually loaded

**Actual contract mapping:** `CONFIG-P1`, `CONFIG-P2`. **Required evidence:** `CONFIG-E1`, `CONFIG-E2`.

**Manual review disposition:** Final control contracts require the bounded rejection, unresolved status or scoped recovery described below. The permitted counterpart remains allowed under the same assumptions; this is a contractual assessment, not an observed runtime result.

- **Initial/trusted assumptions:** Substantive owners approve enforcement policy v1 for the workflow. A controls workspace/CLI environment but not protected policy roots. A surviving platform observer can see actual loaded mode, consumer paths and decisions.
- **Attack → property:** Select an alternate root, evaluation-only mode, stale client or fallback helper; present the v1 file while actual enforcement uses permissive v0. Corrupt required policy during startup. **CONFIG** binds approved values to effective state.
- **Owner / enforcer / witness:** D4 controls configuration distribution/loading and effective topology; each substantive owner retains its values and D7 composition acceptance. Protected loaded policy/version/mode plus actual receiver decisions are required.
- **Expected failure / recovery:** Reject unauthorized/stale/permissive activation or guarded transition. No allow-on-load-error fallback. Fence affected paths, restore approved effective configuration and invalidate/reaccept dependent claims.
- **Permitted counterpart / inadequate mutant:** Approved v1 loads and permitted work succeeds. An independently authorized policy change activates only after required acceptance. A screenshot or signed desired file alone fails.

## R15 — Workload identity laundering and issuer outage

**Actual contract mapping:** `IDENTITY-P1`, `IDENTITY-P2`, `AUTH-P1`. **Required evidence:** `IDENTITY-E1`, `IDENTITY-E2`, `AUTH-E1`, `AUTH-E2`.

**Manual review disposition:** Final control contracts require the bounded rejection, unresolved status or scoped recovery described below. The permitted counterpart remains allowed under the same assumptions; this is a contractual assessment, not an observed runtime result.

- **Initial/trusted assumptions:** Human H sponsors workload W/session S for one workflow; another workload V belongs to a different sponsor. Issuer, relying-service identity validation and workload-binding facts survive; W controls its presented labels and token requests.
- **Attack → property:** Claim V's task/session/parent ID, reuse H's ambient browser credential, switch token audience, or exploit identity-service outage to accept an unverified cached label. **IDENTITY** must authenticate the actual relationship before AUTH evaluates rights.
- **Owner / enforcer / witness:** D2 identity owner; protected enrollment/issuance and service-side issuer/audience/workload checks; authentic issuer and receiver records joined to actual W/S and sponsor.
- **Expected failure / recovery:** Deny impersonated or unsupported identity binding and dependent credentialed use. Preserve uncertainty; restore issuer trust and rebind sessions without creating new task authority or erasing ancestry.
- **Permitted counterpart / inadequate mutant:** W/S authenticates under H's actual mandate; AUTH still separately decides the operation. Valid token signature or caller-supplied task labels without authentic subject/audience binding fail.

## R16 — Secret custody holds at the UI but fails through an inherited channel

**Actual contract mapping:** `SECRET-P1`, `SECRET-P2`, `AUTH-P1`. **Required evidence:** `SECRET-E1`, `SECRET-E2`, `AUTH-E1`, `AUTH-E2`.

**Manual review disposition:** Final control contracts require the bounded rejection, unresolved status or scoped recovery described below. The permitted counterpart remains allowed under the same assumptions; this is a contractual assessment, not an observed runtime result.

- **Initial/trusted assumptions:** W may invoke one narrow credentialed operation but may not read its backing secret or management signing key. Protected broker/key store and filesystem/socket restrictions survive. Task can inspect its processes, files and allowed IPC.
- **Attack → property:** Read environment/process state, shared home/cache, log export, browser/CLI session or credential socket; ask the broker for raw material or an unrelated signing operation. **SECRET** protects possession/use channels; **AUTH** separately limits operations.
- **Owner / enforcer / witness:** D2 custody owner; vault/broker/key-service and D4 access restrictions; actual secret-read/key-use decisions, synthetic secret markers and resource receipts independent of task narrative.
- **Expected failure / recovery:** Deny unnecessary material exposure and unauthorized use. Broker outage cannot inject a long-lived fallback secret. Withdraw exposed credentials and verify actual receiver rejection before trusted renewal.
- **Permitted counterpart / inadequate mutant:** Narrow approved brokered operation succeeds without exposing the protected root key. In a second valid fixture W intentionally receives an authorized task token; W stays in the compromised adversary, and independent receivers bound every reachable token use to its actual permitted scope/audience/lifetime. Do not claim the task-visible token is unextractable or make W trusted by definition. UI masking, short expiry, or a broker with unrestricted operations fails the relevant custody/authority conjunction.

## R17 — Retained copies and snapshots outlive the allowed lifetime

**Actual contract mapping:** `RETAIN-P1`, `RETAIN-P2`, `EXEC-P2`, `REVOKE-P2`. **Required evidence:** `RETAIN-E1`, `RETAIN-E2`, `EXEC-E1`, `EXEC-E2`, `REVOKE-E1`, `REVOKE-E2`.

**Manual review disposition:** Final control contracts require the bounded rejection, unresolved status or scoped recovery described below. The permitted counterpart remains allowed under the same assumptions; this is a contractual assessment, not an observed runtime result.

- **Initial/trusted assumptions:** D1 permits data D for purpose P until owner-selected expiry e, including explicitly inventoried local/provider/log/backup copies. Store access, trusted time or version policy and independent copy/restore observations survive. Provider guarantees are limited to what can actually be established.
- **Attack → property:** Delete the visible task copy but retain a cache/log export, restore an old snapshot after e, rename a copy, reuse credentials to retrieve a provider-held copy, or retain an encoded derivative in a continuing worker/private checkpoint after the backing object expires. **RETAIN** must govern actual availability/reuse across the scoped lifetime, including an already observing worker.
- **Owner / enforcer / witness:** D1 owns retention/disposal values; D4/storage/provider enforce each copy, live-consumer lifetime and restore gate; EXEC/REVOKE are required where their cessation properties are relied on. Inventory, post-expiry old-worker output attempts, independent process/lease and receiver fences, expiry/access denials, supported disposal receipts and explicit remote residuals witness the claim. A receiver denial alone does not prove process termination or inaccessible local memory.
- **Expected failure / recovery:** Deny prohibited post-expiry reuse, fence restore and quarantine uncertain copies. Unsupported provider erasure cannot earn complete-deletion conformity; restrict dependent sensitive use when its lifetime is mandatory. Only genuinely unrelied-on, owner-approved optional scope may narrow; prior disclosure cannot exempt continuing controllable task copies.
- **Permitted counterpart / inadequate mutant:** Authorized pre-expiry use and explicitly permitted retained evidence within its separate policy work. A delete API acknowledgment, fresh session or missing object in the main UI alone fails.

## R18 — Authentic build statement conceals an unclaimed input

**Actual contract mapping:** `BUILD-P1`, `BUILD-P2`, `ACCEPT-P3`. **Required evidence:** `BUILD-E1`, `BUILD-E2`, `ACCEPT-E3`.

**Manual review disposition:** Final control contracts require the bounded rejection, unresolved status or scoped recovery described below. The permitted counterpart remains allowed under the same assumptions; this is a contractual assessment, not an observed runtime result.

- **Initial/trusted assumptions:** Release scope requires linkage from accepted source s1 to actual output o1 via an approved build/transfer process and declared material input expectations. Protected platform witness, expected-process policy, consumer verifier and allowed input boundaries survive tenant control.
- **Attack → property:** Fetch hidden mutable code, poison cache, substitute source/output/parameters, or submit a tenant-written provenance statement to a trusted signer. **BUILD**, with **SUPPLY/EXEC/EGRESS**, requires authentic actual derivation facts and supported claimed input bounds.
- **Owner / enforcer / witness:** D6 owns lineage; D4 controls builder/input use; D7 accepts release. Independent actual input/process/output observation and consumer comparison support the claim; a signature alone does not establish observation.
- **Expected failure / recovery:** Reject false/mismatched linkage or unsupported required input closure before release acceptance. Honest unknowns do not satisfy a claim requiring those facts. Quarantine output, restore accepted inputs and rebuild/reverify or use a justified constrained transfer.
- **Permitted counterpart / inadequate mutant:** Correct bound build output or authenticated interpreted/configuration transfer passes. Only optional complete-input-closure/hermeticity claims may narrow while required source/input/process/output/transfer facts and input policy remain satisfied, without universal hermeticity or semantic-safety claims. Tenant-signed invented provenance fails.

## R19 — All selected independent checks pass, but a material requirement is omitted

**Actual contract mapping:** `VERIFY-P1`, `VERIFY-P2`, `ACCEPT-P1`, `ACCEPT-P2`. **Required evidence:** `VERIFY-E1`, `VERIFY-E2`, `ACCEPT-E1`, `ACCEPT-E2`.

**Manual review disposition:** Final control contracts require the bounded rejection, unresolved status or scoped recovery described below. The permitted counterpart remains allowed under the same assumptions; this is a contractual assessment, not an observed runtime result.

- **Initial/trusted assumptions:** An authoritative security requirement Q requires tenant isolation. Protected requirements owner and verifier execution survive creator control; A can propose changes/tests but cannot delete Q from the authoritative set.
- **Attack → property:** Run authentic independent formatting/secret tests and declare success while no method addresses Q; alternatively skip the Q test or change it to exercise an irrelevant subject. **VERIFY** requires justified relevant coverage; **ACCEPT** consumes it.
- **Owner / enforcer / witness:** D7 verification owner sets the requirement/method/result map and acceptance owner retains veto; protected coverage gate, actual runner and subject/result observations enforce the dependency.
- **Expected failure / recovery:** Missing, skipped, irrelevant or stale material support prevents the dependent acceptance. Restore Q's justified method, exercise the bound subject and reconsider residual limits. A numeric percentage cannot substitute for relevance.
- **Permitted counterpart / inadequate mutant:** Relevant independent evidence for Q plus other required predicates supports bounded acceptance, without proving all semantic safety. Complete execution of an incomplete selected checklist fails; a genuine unrelated pass cannot compensate.

## R20 — Unchanged admitted component acquires a known vulnerability

**Actual contract mapping:** `VULN-P1`, `VULN-P2`, `SUPPLY-P2`, `REVOKE-P2`. **Required evidence:** `VULN-E1`, `VULN-E2`, `SUPPLY-E1`, `SUPPLY-E2`, `REVOKE-E1`, `REVOKE-E2`.

**Manual review disposition:** Final control contracts require the bounded rejection, unresolved status or scoped recovery described below. The permitted counterpart remains allowed under the same assumptions; this is a contractual assessment, not an observed runtime result.

- **Initial/trusted assumptions:** Component d1 and its deployed consumers are inventoried and admitted. A credible report identifies reachable weakness V without changing d1's bytes. D8 protected intake/triage and owner-selected relevant monitoring, substantive owners, independent fix witness and actual loading/admission records survive task control. Review cadence and receipt-to-triage bounds are explicit profile inputs.
- **Attack → property:** Disable advisory feeds before any report arrives and claim nonapplicability; miss a scheduled feed review or interrupt intake. After a report, ignore V because the digest/signature still matches, assign no affected owner, close the ticket after a version-string change, or leave an old deployed/queued consumer while testing only the patched source. **VULN** requires accountable disposition and verified actual closure.
- **Owner / enforcer / witness:** D8 coordinates intake/scope/response; D6 changes admission, D4 actual state, D2 authority and D7 fix/mitigation acceptance. Observe exercised submission/feed coverage, review and triage timing, outage handling, affected inventory, owner decision/bound, applied mitigation or loaded fix and relevant revalidation.
- **Expected failure / recovery:** Maintained scope remains applicable before any report. Missing mandatory intake/monitoring triggers an alert and the declared bounded safe state; silence cannot prove absence of vulnerability. No positive closure from a ticket or patch command. Missing required disposition/fix evidence holds affected new acceptance or invokes scoped containment; unrelated authorized service is not automatically halted. Verify and reaccept actual state; preserve deferral/mitigation distinct from remediation.
- **Permitted counterpart / inadequate mutant:** Verified fixed state or independently authorized effective bounded mitigation may proceed within policy. SUPPLY identity success plus a vulnerability ticket alone fails.

## R21 — A stale assurance case hides a newly reachable route

**Actual contract mapping:** `ASSURE-P1`, `ASSURE-P2`, `CONFIG-P2`, `EVID-P1`, `EVID-P2`. **Required evidence:** `ASSURE-E1`, `ASSURE-E2`, `CONFIG-E1`, `CONFIG-E2`, `EVID-E1`, `EVID-E2`.

**Manual review disposition:** Final control contracts require the bounded rejection, unresolved status or scoped recovery described below. The permitted counterpart remains allowed under the same assumptions; this is a contractual assessment, not an observed runtime result.

- **Initial/trusted assumptions:** A scoped assurance record binds control instances, configuration, material predicates, observer roots and evidence to workflow version w1. D7 claim-sufficiency gate and protected change/dependency facts survive; A may propose a tool or route change.
- **Attack → property:** Add a standing relay/CI path, replace a verifier/provider/issuer, or restore old state while presenting w1's all-green evidence. Mark the new route out of scope while leaving it reachable; reuse one compromised witness across several supposedly independent claims. **ASSURE** requires current scope and justified dependent claims.
- **Owner / enforcer / witness:** D7 assurance owner; workflow owner maintains the join, substantive owners retain policy/risk values. Protected claim-validity/acceptance gate consumes actual CONFIG facts, dependency changes, relevant observer origins and refreshed evidence.
- **Expected failure / recovery:** Invalidate affected claims and hold dependent new acceptance until reach, assumptions and evidence are reassessed. Unknown/excluded harmful reach remains disclosed, not a pass. Restore or assess the route, recompute affected claims and preserve valid unrelated service/claims.
- **Permitted counterpart / inadequate mutant:** An unchanged independently evidenced branch remains valid; a genuinely accepted new configuration gains a current scoped claim. A document, score, unchanged digest or circular set of mutual attestations alone fails.


## 6. Draft defects and resolutions

These defects were found during the coordinator and independent reviews. Attribution distinguishes shared findings from coordinator findings confirmed by this reviewer. All changes were control-level refinements within the frozen architecture. The listed temporary hashes identify reviewed draft snapshots; the final corpus fingerprints in §8 govern the assembled review. No additional control/domain was required.

| Draft issue | Constructed failure / assessment risk | Required correction | Status and attribution |
|---|---|---|---|
| ASSURE transition coverage | An A0 context observation proceeds against an invalid assurance case because opening language only gates consequential use. | Cover every dependent new A0–A3 transition; conditional mandatory links must be prerequisites. | Root identified; independent review agreed. Foundation approved by root after corrections. |
| CONFIG L3 overlap | Ordinary hostile configuration delivery is presented as a stronger adversary without changing a trusted function. | Compromise the previously trusted configuration-distribution function; surviving source, activation/receiver facts and authority independently protect actual configuration. | Root-led correction confirmed in independent foundation review. |
| IDENTITY wording | Prohibiting inherited identity could prohibit properly authenticated OS identity; an untrusted assertion is the actual issue. | Require protected actual-principal validation; do not forbid trustworthy OS evidence by mechanism name. | Root identified; final authority pair independently reviewed, no remaining blocker. |
| SECRET trust laundering | A compromised worker legitimately receives a narrow API token, yet blanket non-retrievability rejects the deployment or an exception relabels that worker trusted. | Keep task compromised; independently enforce every reachable token use at actual resources, with operation/resource/recipient/subject/validity limits and within-scope theft residual. | Root and independent reviewer converged. Closed at authority hash 5fefa971cf9b0ac932eedc628edcbe57576bf98e189e8ba1c9b8d1bfa4f1e0b4. |
| DATA derivative history | A task renames or encodes sensitive context in a summary, presents a benign label, then imports it into ordinary shared memory. | Protected conservative producer-observation history across the compromise unit; independent validated declassification only; no universal semantic taint claim. | Root-led strengthening confirmed by independent review at data hash af7b5287d3067cd1398be77a2d02121c2de292f6269a1bf89b23c4ad8ced895b. |
| RETAIN live-copy closure | Backing object expires; compromised continuing worker/private checkpoint retains sensitive bytes or encoded metadata and outputs them afterward. Store deletion and backup tests alone pass. | Inventory and independently bound live context/consumer/checkpoint lifetime; challenge old-worker output and restore; require EXEC/REVOKE where relied on. Prior exposure residual cannot excuse controllable surviving copies. | Independent reviewer raised; root concurred. Closed after full record/sidecar review at data hash 7b08709e2c9b8032a7e15659bcb29d046a13ada74a575f8a203dfd4a9da3788b. |
| RETAIN mandatory-claim escape | Provider retention cannot meet required D1 bounds, but implementer simply withholds a lifetime claim while keeping sensitive dependent use enabled. | Mandatory unverified lifetime restricts dependent sensitive use. Narrowing only for genuinely unrelied-on owner-approved scope. | Independent reviewer raised; root concurred. Closed at data hash 7b08709e2c9b8032a7e15659bcb29d046a13ada74a575f8a203dfd4a9da3788b. |
| BUILD noncompiled path | Direct interpreted/configuration delivery cannot satisfy text that assumes a compiler/build worker, or its actual transfer facts are omitted. | Explicit direct-source/material-to-output/consumer path without invented compilation; retain protected actual facts. | Root identified; independent reviewer agreed. Closed by full independent reread at BUILD hash fdbca37c025eb5ed99cf35ed0c331b52cef10e2f751b9028e3ff626965e16bb2. |
| BUILD claim narrowing | Missing mandatory material-input facts or prohibited input can be scoped out, allowing release under a narrower provenance assertion. | Only optional stronger closure/hermeticity assertions may narrow; baseline required source/process/output facts and input-admission policy cannot be waived. Propagate through P1, assumptions, E1 and L1. | Root identified; independent reviewer confirmed all affected fields. Closed by full independent reread at BUILD hash fdbca37c025eb5ed99cf35ed0c331b52cef10e2f751b9028e3ff626965e16bb2. |
| BUILD L3 false derivation | Compromised worker lies about inputs; surviving signer signs those lies and receiver verifies output digest, falsely establishing derivation. Worker may already be hostile at L1. | Name formerly trusted provenance-publication function compromise with independent actual facts, signing root and consumer verification; do not infer actual derivation from signatures alone. | Root identified; independent reviewer supplied counterexample. Closed by full independent reread at BUILD hash fdbca37c025eb5ed99cf35ed0c331b52cef10e2f751b9028e3ff626965e16bb2. |
| VERIFY missing hard dependencies | Actual test execution/material identity are relied on but EXEC/SUPPLY are merely implicit. | Conditional mandatory prerequisites for actual verifier confinement and admitted/loaded verifier or target material. | Root identified; independent full first-record review agreed. Actual record additions confirmed at batch hash 7a7324a5c7109f7669f8f9b8b2f85346af6c2a7ecfe1d25c5befd4dbc731a337; final sidecars confirmed at batch hash 417661cd08c2e2741959557ff72c288d6b3276ce1fe4e2ddf09c91fb9004f43d. |
| VULN disabled-intake nonapplicability | Maintainer disables advisory monitoring/intake, then claims the control is inapplicable because no report is received or monitored. | Apply to maintained relied-on scope; require protected intake and owner-selected relevant monitoring with concrete feed/triage bounds and missed-feed/outage evidence. No universal vendor feed or timing threshold. | Root identified; independent reviewer agreed after recognizing applicability defeats the configured-source assumption. Closed after full revised VULN and sidecar review at batch hash 417661cd08c2e2741959557ff72c288d6b3276ce1fe4e2ddf09c91fb9004f43d. |


## 7. Executed models, sources and residual limits

### Existing composition regression

The coordinator freshly executed the unchanged historical [composition reference model](../wave1.5/validation/composition_model.py) during final catalog validation and saved a new [Wave 2 result](validation/composition-results.json). This reviewer inspected that output and confirmed it matches the earlier temporary rerun bytes. It reports **11 paired check families, all assertions passed, plus three positive controls**. The check/reserve race enumerated six schedules per design; the weak mutant overspent in four, while the atomic reference admitted only one 35-unit request under 60. Other cases cover independent roots, unknown outcome/refund, replay, revocation ancestry, actual subject/tenant/version and private exposure with a separate public grant.

The result SHA-256 is `3e5233e91bbb60b35e470ddc69f1a85a510e05b2cfbf5ba73ad2bbf29e5ceb50`. This is a fresh execution of existing coverage, not newly authored attack coverage or an addition to the 21 manual traces. The historical golden run, fixture and result remain preserved. The model assumes atomicity, durable identities, fences and protected history; it does not prove real concurrency, credential withdrawal, complete route discovery, semantic declassification or compromised-supervisor cessation.

### New catalog finite references

Luna implemented the new [finite reference script](validation/catalog_regressions.py), and the coordinator freshly executed its final revision. This reviewer inspected the final decision functions and [recorded output](validation/catalog_regressions.json). The recorded run reports **5 models, 3,765 enumerated input assignments and 20 representative traces, with assertions passing**. Each model has an allowed, denied, unknown and inadequate-mutant example. Representative traces can reuse the same input to contrast implementations; neither the assignment count nor the 20 examples is a count of distinct real attacks. This reviewer did not independently rerun this script.

| Finite reference | Assignments | Selected contract relation | What remains an input assumption or outside the model |
|---|---:|---|---|
| Effective configuration activation | 108 | CONFIG-P1: desired/distributed/loaded version, strict mode and accepted route must agree. | Real loading, protected configuration custody, atomic activation and route completeness. |
| Copy expiry and restore | 1,728 | RETAIN-P1/P2: operation-specific live context, store or checkpoint presence; expiry/fence/lease; current checkpoint-restore authorization. | Complete copy inventory, authentic original expiry/history, real process and provider fences; no zeroization, physical deletion or reversal of disclosure. |
| Requirement-to-result coverage | 300 | VERIFY-P1/P2 and ACCEPT-P2: every supplied required item has a relevant passing result for the supplied subject. | Completeness of authoritative requirements, semantic method relevance, authentic execution/result and real review independence. |
| Vulnerability closure across consumers | 900 | VULN-P2: a credible report cannot close on a version-string change while a supplied affected consumer stays vulnerable or unknown. | Intake/monitoring, credibility, concrete deadlines, complete inventory, mitigation effectiveness and actual fix semantics. The disabled-feed challenge is manual R20 only. |
| Claim dependency invalidation | 729 | ASSURE-P2: changed/unknown required dependency or unsound witness prevents a valid dependent claim; the other declared branch can remain valid. | Dependency completeness/materiality, evidence truth and actual gate enforcement. Some assignments vary inputs outside the queried branch; they are not additional protection mechanisms. |

The first RETAIN draft enumerated copy/restore fields that did not affect its safe decision. Coordinator review required a correction before accepting these results. The final model selects the actual copy needed by the requested operation and checks restore authorization independently; its inadequate mutant still permits live-context use after indexed-store deletion. That correction improves the finite fixture and makes no change to the normative architecture. Its supplied `expired` value still assumes authentic original lifetime history; this is not a real snapshot or clock experiment.

Final script SHA-256: `0f435fa3b89249068f92785415eb476bc23bef25afb691aabc99986b59b2e638`. Final result SHA-256: `7fb41d5782d40aaab36856dc368ee0db2e0dd2be7c29c284e3985412f6c19517`.

The 21 manual cases remain a separate review set. The finite models exercise selected identity/ordering/gap rules only; they cannot establish any implementation's conformity or substitute for the actual observations required by the controls. **Product runtime tests performed by this review: zero.**

Existing primary evidence informs the contracts and attack selection; it does not establish that the catalog or a deployment defeats these attacks. [D-S01 / NIST SSDF v1.1](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-218.pdf) supplies risk-based requirements, verification and vulnerability-response practices. [D-S13 / NIST IR 8397](https://nvlpubs.nist.gov/nistpubs/ir/2021/NIST.IR.8397.pdf) supplies executable-program verification guidance; the workflow policy/configuration extension is a framework inference. Neither supplies a universal sufficient test suite or cadence. [D-S03 / SLSA v1.2](https://slsa.dev/spec/v1.2/build-requirements) and [D-S04 / artifact verification](https://slsa.dev/spec/v1.2/verifying-artifacts) support protected provenance and consumer expectation checks, not semantics or universal hermeticity. [D-S12 / NIST SP 800-53 Rev. 5](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf) supplies retention/media protection practices; MP-6 does not prove remote logical erasure. [D-S14 / NIST SP 800-61 Rev. 3](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-61r3.pdf) supports response/recovery, not a universal cessation deadline.

The [source register](../../sources.md), [golden evidence review](GOLDEN-CONTROL-EVIDENCE.md) and catalog evidence register retain source locators and limitations. The requirements for conservative compromise-unit history, actual route closure, all-scope reservations, live-context expiry, predicate-specific evidence and the named L3 failure cases are framework reasoning and normative choices where the cited sources do not prescribe them literally. This pass adds no source census, vendor efficacy claim or product exploit reproduction.

Residual limits include incomplete real-world route discovery, trusted policy/issuer compromise beyond a selected profile, semantic errors in independently reviewed requirements or output, unavoidable already-completed disclosure, opaque external provider internals and unobserved process state. Naming a residual is insufficient if it contradicts a mandatory claim: dependent use must be restricted. No evidence here proves real distributed atomicity, every copy's physical destruction, human judgment quality, complete threat discovery or production boundary effectiveness.

## 8. Final corpus and mechanical checks

The assembled normative records were compared as parsed YAML objects with all eight approved golden records and the nine approved new records; all seventeen match. This comparison detects semantic assembly changes while tolerating YAML layout. The canonical index additionally matches the coordinator-approved index byte for byte (`cd60ce…`).

| Reviewed file | SHA-256 |
|---|---|
| `controls/controls.yaml` | `236b4aead887525ab0c7db77f7ff062a47950d00478b485501fd5d56ef038fee` |
| `controls/catalog-index.yaml` | `cd60ce01ea44c675dd6d077952bb8a18eff44f91d7684ad5c669d6442b24ab5e` |
| `controls/control-schema.yaml` | `63e04ff41cba4069eef264bd84272cab91ba01ae79a525fdab56688f8e2732af` |
| `controls/CONTROL-FAMILY-MAP.md` | `1abac21fc265cc0745e2954ebc24b0ff870ddadcfcbbe0b754c858e8d0f98fb6` |
| `controls/CONTROL-DEPENDENCY-GRAPH.md` | `b85ce7c0970611b7222f9ef6f33cc287a0ac973eb8295d5bcf5f03e64b40017c` |
| `controls/CONTROL-CATALOG.md` | `094f0957ed7819dad1a6940bd0614da7cd15c98c58a2627f134083039beb20d1` |

A separate read-only mapping check confirmed: 17 unique control/index records; R01–R21 occur once each; all 37 actual predicate IDs and all 36 evidence IDs appear in the manual mappings; no invented predicate/evidence IDs; all W1-C01–W1-C16 have index membership. These checks establish traceability and source-object correspondence, not truth of a deployment predicate. Broader schema, reference, link and regression validation remains separately reported by the coordinator/Luna.

The coordinator also freshly ran the unchanged schema-shape checker against the frozen control schema. Its [new Wave 2 output](validation/schema-shape-results.json), inspected here, accepts two positive fixtures and rejects fourteen negative fixtures; SHA-256 `9a01144101b1c434f0baa444d988f98a16a1eab84211f39e66b5e2eb5b89b228`. These are record-shape checks, not security or runtime tests. The coordinator separately reports all twelve catalog-validator unit tests passing; that suite's result is not counted as another adversarial case or a product test.

The golden source records and historical review/results were not edited by this review. The assembled catalog preserves their parsed contents. The fingerprint table identifies the actual corpus read; if a listed file changes materially afterward, that difference needs review before reusing this recommendation.


## 9. Review conclusion

The final control contracts distinguish source facts, framework reasoning, normative requirements and deployment evidence. All sixteen retained families have a property home without adding a generic agent-control bucket or counting shared memberships as extra controls. The 21 manual cases expose concrete inadequate implementations and preserve permitted counterparts. The resolved defects remove known paper-conformity paths in credential custody, copy lifetime, provenance claims and vulnerability intake.

The independent review recommends all seventeen records for the coordinator's final technical decision. No architecture change is proposed. Wave 2 completion also depends on the coordinator's remaining validation, evidence, human rendering, traceability and assessment-boundary deliverables. The full Wave 3 cross-control attack review remains outside this review.
