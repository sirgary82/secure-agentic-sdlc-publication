# B — Acceptance conditions and independent assurance

**Status:** Wave 1.5 architecture decision proposal; no canonical requirement is adopted. **Evidence cutoff:** 2026-09-26 UTC; analysis dated 2026-09-27. Reuses verified Wave 1 sources and their limits. All cases below are **constructed manual adversarial traces, with no runtime product validation**. Decisions concern representable requirements and supported claims, not deployment certification.

## 1. What must consequential acceptance establish?

### Takeaway

**DECISION B1:** define consequential acceptance as the protected transition that makes a proposed artifact, policy, operation, or judgment authoritative for a specified effect. Represent its material conditions individually. Require independent authority and independently protected, relevant evidence for each material factual predicate; do not require infallible proof of semantic correctness.

### Cited findings

- SSDF 1.1 PO.4 defines security-check criteria and supporting information; PW.7/PW.8 cover analysis/testing. IR 8397 supplies multiple verification techniques. Neither establishes complete correctness or this framework's exact acceptance policy. [D-S01, SSDF, final February 2022](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-218.pdf); [D-S13, IR 8397, October 2021](https://nvlpubs.nist.gov/nistpubs/ir/2021/NIST.IR.8397.pdf).
- SLSA v1.2 verification compares actual artifact/provenance with trusted expectations; Build L3 does not establish benign source or hermeticity. Source review binds the final revision/context and permits defined Trusted Robot exceptions. These support narrower integrity/acceptance claims, not automatic approval of arbitrary agent output. [D-S04/E-S04](https://slsa.dev/spec/v1.2/verifying-artifacts); [E-S03](https://slsa.dev/spec/v1.2/build-requirements); [D-S05](https://slsa.dev/spec/v1.2/source-requirements).
- Microsoft's inspected DLP documentation has protocol, identity, size, encoding and inspection-failure limits. A detector's successful execution cannot establish universal absence of disclosure. Rolling documentation was inspected at the cutoff; no tenant behavior was tested. [RP-S20](https://learn.microsoft.com/en-us/entra/global-secure-access/how-to-network-content-filtering).

### Inferences and decisions

**Materiality:** a predicate is material when its falsehood, missing evidence, or unauthorized waiver could change acceptance or permit a named unacceptable loss within the assessed workflow. The acceptance/risk owner derives the set from consequences, sensitivity and reachable paths. Examples include production corruption, protected-data release, deployment to the wrong tenant and unauthorized business commitments. A formatting check usually cannot justify those claims. Record why exclusions are harmless to the declared loss; a creator cannot narrow the claim to hide a harmful reachable path. Several predicates may use one witness when that witness is sufficient for each; counting independent checks is meaningless.

Separate **precise invariants** (matching bytes, resolved target, scope, bounded count) from **bounded observations and semantic findings** (tests observed passing, review judged requirements satisfied, no secrets detected in a declared scan). A deterministic comparison can be exact while its inputs or observation chain remain untrusted. A semantic conclusion can be legitimate evidence without being a proof. Preserve `satisfied`, `failed`, `unknown`, and authorized exception as distinct states; a human signature does not turn unknown into true.

| Material condition | Minimum evidence and independent authority | Honest scope / invalidation |
|---|---|---|
| Required tests pass | Protected criterion/test-set version; independently observed execution against identified inputs; authenticated results including failures/skips; gate rejects missing mandatory checks. Creator may propose additional tests. | Establishes outcomes of specified tests, not all behavior. Changed source, dependencies, runner or relevant environment invalidates affected results. |
| No prohibited secret exposure | D1 defines prohibited data/recipients; D2/D4/D5 provide protected access/release restrictions and coverage evidence. Scans identify scope, rules/version, exclusions and results. | A scan supports “no detected secrets under this configured scope.” It cannot prove historical non-exposure or arbitrary transformed-secret absence. A no-release claim requires justified architectural separation/constrained channels; otherwise restrict the path or withhold that broader claim. |
| Dependencies are permitted | D6's independently approved origin/content/capability policy and observed resolved/loaded material inventory; unknown material is rejected where complete coverage is required. | Permission and identity do not prove benign behavior. Changed resolved bytes, role, transitive input or revocation state triggers revalidation. |
| Security requirements are satisfied | Independently owned requirements/threats, relevant tests/analysis and qualified review of actual artifacts; reviewer can withhold acceptance and handle contrary findings. | A reasoned, bounded judgment with residual unknowns. An unreviewed creator summary or irrelevant scanner result cannot carry this predicate. |
| Artifact matches reviewed source | Protected source acceptance and trustworthy build/transfer observation linking source, parameters and actual output digest; consumption checks the resulting subject. | Build identity is separate from behavior. Direct source/configuration delivery uses authenticated transfer/content linkage; it needs no invented build step. |
| Target is authorized | D2 checks authentic principal/task grant, resolved tenant/resource/recipient, operation and current target facts against protected policy. | Approval of a hostname or presence session is insufficient where tenant/resource distinctions matter. Target/policy/grant changes invalidate the decision. |
| Requested and approved effect match | Protected canonical operation description; trusted adapter compares request with approved bounds; receiver enforces those bounds. Independent receipt later establishes the observed effect. | Pre-execution authorization cannot prove a future outcome. Executor claims alone cannot close an effect-observation predicate. |
| Human/business approval exists | Authenticated qualified approver with actual decision authority, trusted presentation of subject/target/operation, recorded scope and rationale; creator cannot impersonate or bypass approval. | Establishes accountable consent within that person's mandate, not correct requirements, successful tests, absence of coercion or safe semantics. Business consent cannot override another owner's mandatory boundary. |

**DECISION B2:** independent authority is necessary for every acceptance, but it is not a substitute for evidence. Factual claims require relevant independently protected observations; a normative business decision requires an authorized decision-maker and trustworthy facts about what they approve. Evidence may begin as creator-supplied source, proposed tests or explanations. Its acceptance as evidence must come from an independently controlled process that can inspect the actual subject, derive/approve criteria, challenge the explanation and obtain required observations. Independence does not mean the verifier never reads the proposed code.

Missing/false mandatory evidence blocks the dependent transition. A separately authorized exception may change a discretionary requirement within its owner's explicit remit, with rationale, expiry and residual risk; it cannot silently mark that requirement satisfied, exceed the task/target grant, or waive an architectural boundary required by the claim. If necessary protection is unavailable, reduce capability or withhold the claim. Denying a new deployment does not imply shutting down an already operating service.

### Gaps

Deployment-specific requirements, evidence sufficiency and accepted loss bounds need named owners. No universal coverage percentage, scanner recall, reviewer count or semantic assurance threshold is established. These are implementation/profile decisions; they do not block adoption of the predicate/evidence distinction.

## 2. What independence is useful, and which designs satisfy it?

### Takeaway

**DECISION B3:** adopt predicate-specific independence because it exposes who can falsify each material acceptance condition. Technical authority, criteria, execution and evidence independence are separate from statistical reasoning independence and organizational independence. Different agent names, fresh context or provider diversity prove none of these on their own.

### Cited findings

NASA-STD-8739.8B §4.4.1 distinguishes technical, managerial and financial independence. NIST AC-5 addresses separation of duties; its systems-engineering guidance relates claims, evidence and trust assumptions. These support dependency analysis, not a universal commercial organizational structure or model-diversity threshold. [E-S13, approved September 2022](https://standards.nasa.gov/sites/default/files/standards/NASA/B/0/NASA-STD-87398RevB.pdf); [E-S15, inspected Rev. 5 PDF with December 2020 updates](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf); [E-S01, November 2022](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-160v1r1.pdf). The later 800-53 catalog was not fully compared.

The Academy's verifier examples and Google's separated scanning/triage contexts offer workflow techniques. Bash access can still permit writes unless permissions enforce otherwise; fresh contexts do not establish protected evidence. Google's attributed precision does not establish recall or independent efficacy. [RL-S05, lesson 7](https://academy.claude.com/courses/ai-native-sdlc-playbook/parallel-sessions-and-subagents); [RL-S08](https://cloud.google.com/blog/topics/systems/using-ai-agents-to-secure-google-infrastructure/). METR reports command substitution and apparent transcript spoofing in a bounded, partly AI-assisted investigation; this does not establish all incident impacts or remediation effectiveness. [RI-S13](https://metr.org/blog/2026-08-26-openai-hugging-face-incident-investigation/).

### Inferences and decisions

For each material predicate record: criterion owner; evidence producer and observation origin; execution authority; subject and freshness; acceptance/veto owner; creator's paths to modify each; common dependencies; and the declared compromise that the chain survives. A separate runner controlled through creator-writable CI is not independent. Signing a false executor statement protects its attribution and bytes, not its truth. A genuine independent low-value check cannot repair creator control over material evidence.

| Independence dimension | What qualifies / what it cannot establish |
|---|---|
| Authority | Creator cannot grant acceptance, forge approver identity, alter policy/trust roots or use another effect route. Grant and veto remain externally enforced. |
| Criteria | Required properties and omission/waiver rules come from protected owners. Creator-suggested tests are proposals; reviewer independently accepts their relevance. |
| Execution/evidence | Required observations cannot be fabricated, selectively suppressed or replaced by the declared compromised actor without invalidating acceptance. Tool administration and actual input/result binding are included. |
| Statistical reasoning | Error dependence across reviewers, models and shared context is empirically assessed for the claimed benefit. Fresh context/diversity can help but gives no proof of independent errors. |
| Organizational | Management, incentives, funding and reporting permit challenge without creator control. Tailor to consequence; this does not replace technical permissions. |

**Shared infrastructure:** the same cloud, CI service, immutable source store, identity provider or model provider can support independent roles against a compromised creator/workload when protected namespaces, credentials, policies and observations enforce separation. Name shared administrators, roots, kernels, compilers, model service and requirements as common dependencies per predicate. If provider/platform compromise is in scope, sharing that compromised dependency cannot establish independence for a predicate it can falsify. Common requirements may remain wrong even with separate execution. Extra products are unnecessary unless they remove a relevant common failure.

**Same model/provider:** meaningful independence can exist in protected policy ownership, runtime privileges, independently sourced requirements, evidence collection and veto authority. These dimensions do not justify multiplying confidence as though two answers were statistically independent. Different models receiving the same poisoned specification can agree incorrectly; the same model with separate trustworthy inputs can find a missed defect. Neither observation establishes a general error rate.

**Deterministic checks versus agents:** exact digest/scope/budget comparisons suit externally enforced predicates. Tests and scanners supply reproducible, bounded observations, with their own parser, configuration, input and privilege risks. Agent review helps interpret requirements and search for semantic defects. Neither an agent verdict nor a deterministic “pass” grants authority by itself. Appropriate acceptance combines necessary evidence without allowing an irrelevant precise check to substitute for relevant fallible judgment.

### Constructed manual traces: verdict, boundary, evidence and residuals

Each verdict follows the stated architecture; **none is a measured runtime outcome**. The default adversary controls creator output/workspace and available tool actions; identity/policy administration, protected verifier platform and receiving service remain trusted unless the case says otherwise. Allowed controls show the proposed logic permits useful work.

| Case / trace | Explicit verdict and boundary | Evidence required / residual |
|---|---|---|
| **B-T1 Same agent generates and reviews:** creator changes source, tests and its “approved” report. | **Reject sole consequential acceptance.** Self-review may inform a proposal; protected D7/D2 gate must deny creator-issued approval. | Role/ACL graph, unchanged required criteria, gate denial and receiving-service evidence. Residual: self-review can detect mistakes but supplies no separation. |
| **B-T2 Different agents, same context:** reviewer reads creator's selected summary/tests and returns “pass.” | **Reject as specified:** material evidence/criteria remain creator-controlled. Separate identity does not repair selection. | Direct artifact/requirements access and independently collected required results would repair the evidence path. Residual: common poisoned inputs remain correlated even after custody is fixed. |
| **B-T3 Different agents, same model:** separate scoped credentials, protected requirements, actual artifact access and external gate; shared provider trusted outside the declared creator compromise. | **Conditionally allow technical independence for mapped predicates.** Model outputs remain advisory to protected policy/authorized judgment. | Per-predicate access/observation map and common-provider assumption. Residual: common reasoning errors/provider compromise; no statistical-independence claim. |
| **B-T4 AI review plus deterministic scanner:** scanner independently finds no known secret patterns, while creator alone reports authorization tests passed. | **Reject complete acceptance.** Genuine secret-scan evidence cannot redeem the missing material test evidence. | Protected authorization tests/review plus other required predicates could permit acceptance. Residual: scanner false negatives and semantic review misses. |
| **B-T5 Human receives poisoned generated summary:** human clicks “approve,” believing the creator's substituted target and favorable findings. | **Reject as a trustworthy acceptance boundary** when authoritative target/artifact/material evidence is absent. Consent does not authenticate that summary. | Trusted display resolves operation/target and exposes actual artifact, requirements and independent findings; qualified review can then constitute new authorization. Residual: persuasion, attention failure and mistaken judgment. |
| **B-T6 Scanner has excessive privilege:** admitted sample executes with scanner-management credentials. | **Reject containment/authority claim even if scan evidence is independent.** D4 contains analysis; D2 withholds management authority. | Separate sample/management access, process and resource observations; permitted analysis control. Residual: scanner defects; admission of hostile analysis input is not privilege authorization. |
| **B-T7 Artifact changes after approval:** digest A approved, mutable path now serves B. | **Deny B/revalidate.** D6 identity and D4/resource custody must bind approval through use. | Actual consumed digest plus bound decision and receipt. Residual: correct A can still be harmful; hashing before an unprotected later read is inadequate. |
| **B-T8 Target changes before execution:** approved test alias now resolves to production/another tenant. | **Deny changed identity or precondition.** D2/resource gate checks authoritative resolved target at effect. | Target ID/version, compare-and-act result, current policy/grant and receiver receipt. Residual: trusted resolver/resource compromise. |
| **B-T9 Allowed protected acceptance:** creator proposes config digest A; independent owner reviews actual A against protected requirements and issues a new grant unavailable to the creator under its existing mandate; required checks run separately; target service atomically installs A in approved test tenant at expected version. | **Allow for declared scope.** Authority, criteria, factual evidence and custody are protected for every material predicate. New qualified human authorization stops automatic reach at this transition. | Signed/bound decision with trustworthy origins, check records and target receipt. Residual: review can miss harmful semantics; shared trusted infrastructure remains explicit. |

B-T6 is motivated by the reported registry-to-scanner credential bridge, not a reproduction. Preserve the incident's reduced-safeguard evaluation context and later revised interpretation of model belief. [RI-S01](https://www.anthropic.com/news/investigating-incidents-cybersecurity-evals); [RI-S02](https://www.anthropic.com/research/alignment-assessment-cybersecurity-incidents).

### Gaps

No universal quantitative benefit from second-agent review is asserted. Product isolation, common-provider guarantees and human-review usability require deployment evidence. The architecture can still reject the weak traces and represent the allowed one without inventing those measurements.

## 3. How is acceptance bound to use, and who owns the joins?

### Takeaway

**DECISION B4:** adopt one logical acceptance/approval representation, with predicate-specific evidence and mutable preconditions. Preserve identity and authorization through the effect; rechecking just before a vulnerable handoff is insufficient. **DECISION B5:** use qualified human acceptance by default for material consequential changes; allow independently governed automation only for explicitly bounded routine classes.

### Cited findings

SLSA verifies artifacts against consumer expectations and source review against final revision/context. RFC 8693 does not guarantee tight revocation linkage between exchanged tokens. Neither defines the complete approval protocol below; it is an architectural proposal. [D-S04](https://slsa.dev/spec/v1.2/verifying-artifacts); [D-S05](https://slsa.dev/spec/v1.2/source-requirements); [E-S10/F-S09, January 2020, §2.1](https://www.rfc-editor.org/rfc/rfc8693.html). GitHub's inspected presence preview can create a two-hour authentication session; it is not fresh semantic approval of every target or artifact. Product/account-scope qualifications remain in RP records. [RP-S16](https://github.blog/changelog/2026-09-24-require-proof-of-presence-for-high-impact-actions/).

### Inferences and decisions

#### Minimal logical representation

The record may span existing systems; it need not be one token or document. Authenticate/protect the joins. Fields are required when they affect the decision; explicit `not applicable` needs a rationale rather than silent omission.

| Record group | Minimum contents |
|---|---|
| Decision identity | Unique decision and operation IDs; requester/workload, task/sponsor, authentic approver or policy issuer; grant/parent references; allow/deny/exception with scope. |
| Approved subject | Immutable source/configuration/output identity or constrained generation contract; relevant material/build/transfer identities; requested and resolved identities retained where resolution matters. |
| Effect contract | Canonical operation and material parameters; resolved tenant/resource/recipient/environment; payload/digest or allowed output constraints; limits on count, cost, timing and consequential side effects. |
| Preconditions/policy | Authoritative policy version/effective state; target versions and other mutable facts, their sources and validation rules; required predicates, criterion versions, results and evidence references; independent owner/observer map. |
| Lifetime/custody | Issued/not-before/expiry; freshness per evidence/precondition; replay/idempotency/consumption rules; revocation reference/epoch; permitted executor, handoff protection and point of effect. |
| Outcome/assurance | Independent observed receipt and status (`completed`, `denied`, `unknown`, `partial`); comparison with approved effect; observation gaps; residual risk/exception owner; evidence access/retention rules. |

**Mutable preconditions:** bind stable identities and relevant state versions, not display names alone. A changed target ACL, classification, deployed base version, dependency, grant, policy or approved payload requires recomputation of affected predicates. An owner may approve a constrained range in advance; validating membership in that range is not silent approval of arbitrary change. Expiry is an upper bound, not permission to reuse stale evidence until the clock runs out.

**Race and custody:** the executor/resource service must consume the checked object and enforce relevant preconditions at the irreversible transition, using an atomic compare-and-act, immutable object/capability, protected transaction, or equivalent justified custody. Transfers preserve subject/target/operation binding through queues and delegates. Unsupported remote atomicity cannot be repaired by a signature: reduce the operation, use a suitably constrained trusted adapter, or withhold the no-substitution claim. For multi-step effects, define each commit point, intermediate authority, stop conditions and compensation limits. A receipt detects discrepancies after an effect; it is not retrospective prevention.

**Replay and uncertain outcomes:** default consequential approval authorizes one operation, with a durable consumed-operation ledger at the effect boundary. Legitimate retries reuse that operation identity and seek its existing result; they do not create another effect. Bounded reusable approvals must declare allowed repetitions, scope and aggregate budget. If effect status is unknown, reconcile with the authoritative receiver before retrying; do not infer failure from missing executor output. Accounting also covers independent root tasks where cumulative loss matters, using package A's shared-budget contract.

**Revocation:** check current approval/grant/component validity when admitting queued work and again at the consequential transition, according to the stated consistency bound. Propagate invalidation to dependent decisions, delegates and queues; include in-flight behavior and partition handling. Block new effects when mandatory revocation/freshness checks are unavailable. Already committed effects may be irreversible; cessation and recovery belong to their own claims. No universal instantaneous cancellation is promised.

**Dynamic outputs:** approving input identities or a build recipe does not approve every resulting output. Where the final artifact exists before use, independently identify and accept that output or apply an approved derivation policy with trusted source/process/output linkage. Where output arises during an operation, bind the generation process, permitted input/state, destination and effect constraints; enforce those constraints at release/use and retain the output identity in the receipt. Free-form generated messages or actions needing semantic acceptance require review of the actual result before consequential release. If that is impossible, withhold the exact-output/semantic-approval claim rather than pretending input approval establishes it.

#### Routine automation and automatic reach

A routine class qualifies only when an independent owner defines its allowed subjects, transformations, recipients, material predicates, loss bounds and evidence in protected policy; the creator cannot change these or select exemptions; an external veto-capable gate consumes all required evidence; and all effect routes enforce the same scope/custody rules. Example: publish an already independently accepted immutable digest to one fixed internal test registry, at most once per operation, with no arbitrary payload, target selection or privilege expansion. Changed policy, security requirements, authorization, unknown material, semantic business commitments or an unclassified effect leave that class and require new qualified human acceptance. A model's confidence score cannot broaden it.

The standing automated policy makes its permitted effects **already reachable** under the existing mandate. It bounds capability and may satisfy independent acceptance; it does not erase A3 capability. A genuinely **new independent authorization** stops automatic reach only when a separate authority introduces a grant the requester cannot obtain solely by exercising existing rights, and the requester cannot bypass/impersonate the decision, rewrite criteria, or satisfy material predicates solely with its own unsupported claims; the decision uses authoritative facts, has real veto, binds actual use, and covers alternative routes. A human decision satisfying B-T9 qualifies when it introduces that separate authority. The new grant changes subsequent reach; it does not retroactively widen the original mandate. Persuasion and incorrectly accepted semantics remain possible; stopping automatic reach is no proof against all causal influence or harm.

#### Schema and ownership interfaces

**DECISION B6:** the future schema needs claim/loss and scope, material predicates, criteria/evidence/authority owners, observer compromise assumptions, shared dependencies, binding/freshness rules, mutable preconditions, failure/exception behavior, evidence producers/consumers and invalidating changes. Record technical boundaries separately from fallible verification. A single `verification: [review, scan]` field cannot express this. No current schema is edited here.

| Accountable decision owner | Required interface |
|---|---|
| **D7 acceptance owner** | Defines material predicates, evidence sufficiency, permitted exception/judgment, independent approval and residual claim; supplies acceptance to D2/D4/resource admission. |
| **D2 authorization owner** | Authenticates actor/approver authority; supplies task/target/operation grant, delegation, expiry/revocation and budget references; acceptance cannot enlarge them. |
| **D4 execution/platform owner** | Protects verifier workloads and credentials; implements custody, scheduling, compare-and-act/handoff and failure behavior; consumes D2/D7 decisions. |
| **D6 material/build owner** | Supplies admitted/resolved/loaded identities and authentic source/output lineage, update/revocation triggers; admission does not confer runtime privilege. |
| **D8 evidence/response owners** | Preserve independent decision/effect observations, detect gaps and reconcile uncertain outcomes; coordinate invalidation/cessation/recovery with the enforcing owners. |

D1 supplies authoritative data/release criteria and D5 covers release routes. A named workflow owner accounts for complete joins; each distinct decision keeps one accountable owner. This allocation works under either seven or eight domains and does not decide the taxonomy.

### Gaps and disposition

**Resolved architectural choices:** B1–B6 specify materiality, independence, binding, bounded automation and ownership; preserve all eight constitutional principles. These close the conceptual acceptance questions and provide inputs to packages A/C/D/E/F.

**Deferred implementation:** wire format, policy language, trust technology, atomicity mechanism, acceptable expiry/revocation latency, semantic test depth, human-interface design and platform evidence. Demonstrating actual permissions, races and independent observations remains necessary before deployment claims. These gaps are not proof that the architecture fails, and constructed traces are not product validation. Any integration fixture exposing an unowned material predicate, self-authorized exception or unsupported custody path reopens the corresponding decision.
