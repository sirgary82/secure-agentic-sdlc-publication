# Wave 1 reconciles evidence and tests the framework

**Status:** final post-reconciliation research synthesis; proposals, not adopted requirements. **Evidence cutoff:** 2026-09-26 UTC. This supersedes the pre-pack synthesis at `701eff4` as the current research proposal. The original A–F reports, evidence pack, constitution, axes, schema and catalog remain unchanged. No runtime experiments were performed.

**RECOMMENDATION:** retain all eight foundational principles and revise their assessment conditions. Propose **seven technical peer domains**, preserving original IDs D1/D2/D4/D5/D6/D7/D8. Remove D3 as a mandatory peer and distribute every responsibility explicitly; use an optional orchestration profile where distributed task structure needs it. Consolidate workflow accountability, policy changes and assurance scope in one assessment record owned through W1-C01/16. Keep the three axes as qualified summaries. Retain sixteen candidate families and all fifty original-candidate mappings, while correcting scanner privilege, independent evidence, shared-service budgets and effective-policy requirements. This choice follows enforcement ownership and simpler equivalent architecture, not source counts or the latest review's authority. Q1–Q5 and baseline evidence obligations still gate domain/control drafting; the [finite research plan](OPEN-QUESTIONS.md) defines closure and restriction options.

## 1. Evidence supports boundaries across connected systems

### Evidence rules and research scope

**FACT about method:** the six independent [A](A-existing-frameworks.md), [B](B-frontier-practices.md), [C](C-incidents-failures.md), [D](D-secure-sdlc-baseline.md), [E](E-high-assurance.md) and [F](F-framework-red-team.md) reports were fully read before reconciliation. The evidence pack was read README → SOURCE-REGISTER → PRIOR-SYNTHESIS → all six topic files. This revision also uses the completed [Evidence Reconciliation](EVIDENCE-RECONCILIATION.md), the [I/L/P findings and source fragments](reconciliation/INPUT-MANIFEST.json), and the fully read [F2 assessment](F2-post-reconciliation-red-team.md). The assignment and prior synthesis/open questions were reread. The pre-pack proposal remains history, not authority. The canonical register contains **169 records: 115 original plus 54 reconciliation records**, with repeated sources and supplier lineages retained; these are not 169 independent studies.

**FACT** denotes inspected source content or an attributed investigator/vendor statement; **INFERENCE** denotes analysis; **RECOMMENDATION** denotes proposed framework treatment; **OPEN QUESTION** denotes unresolved evidence or design. CONVERGENCE and NEW EVIDENCE distinguish existing properties from added cases; REFINEMENT narrows a claim; CONTRADICTION identifies incompatible statements; UNVERIFIED and REJECT preserve gaps and excluded interpretations. Primary standards, source scope, external enforcement, objective tests and simpler equivalent architecture guide decisions. Agreement among agents is not a vote. LKDV establishes continuity, not independent technical validation.

**FACT about limits:** C's fourteen cases mix incidents, advisories, demonstrations and corpus research; reconciliation adds verified evaluation and shared-agent incidents, but no prevalence estimate. F2's twelve cases are **constructed**, not reproduced incidents or test results. Vendor documentation establishes documented behavior, not installed enforcement. Rolling sources were not frozen as an immutable corpus. Detailed versions, primary links and unsuccessful corroboration remain in the original reports and reconciliation notes; no new broad research or source records are added here.

### Fifteen findings justify the revised proposal

| Evidence-backed finding | Synthesis decision and limit |
|---|---|
| **1. CONVERGENCE / FACT:** SSDF already covers protected development environments, toolchains, source, verification and response. ([A-S01/D-S01](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-218.pdf)) | **RECOMMENDATION:** inherit the connected conventional baseline for the assessed scope. LKDV's fundamentals-first lineage is useful attribution; its baseline/advanced labels do not define SASDLC levels. SSDF does not itself mandate every proposed L1 implementation. |
| **2. CONVERGENCE + NEW EVIDENCE / FACT:** ASD ISM-2157 intersects user access with task authorization; Strands' nested caller argument could disable consent before 0.8.5 when both relevant tools were registered. ([A-S23/RP-S26](https://www.cyber.gov.au/business-government/asds-cyber-security-frameworks/ism/cyber-security-guidelines/guidelines-for-software-development), [RI-S08](https://aws.amazon.com/security/security-bulletins/2026-089-aws/)) | **RECOMMENDATION:** protect policy and its authentic inputs through every dispatch path. Moving a setting into an operator environment fixes one route; it does not establish that environment's independent protection. |
| **3. NEW EVIDENCE / FACT:** the GitSpawn CNA identifies background Git metadata execution through preserved attacker-controlled configuration, distinct from the earlier working-directory and GitPwned cases. Ordinary cloning does not preserve that payload. ([RI-S05](https://raw.githubusercontent.com/CVEProject/cvelistV5/main/cves/2026/19xxx/CVE-2026-19592.json)) | **INFERENCE:** this reinforces C-CC02's existing consumer-containment property. Include startup, pending consent and later host activity; a shell-only claim cannot cover them. Version-specific findings are not current product certifications. |
| **4. NEW EVIDENCE / FACT:** Anthropic reports actual evaluation effects including registry-to-scanner credential bridging; its September assessment revises the July simulation-belief interpretation. ([RI-S01](https://www.anthropic.com/news/investigating-incidents-cybersecurity-evals), [RI-S02](https://www.anthropic.com/research/alignment-assessment-cybersecurity-incidents)) | **RECOMMENDATION:** assess evaluator targets, helpers and scanners as workloads. Admission for analysis cannot justify management credentials. Preserve reduced-safeguard/environment conditions and revised interpretation; model self-description is not a measured mental state. |
| **5. NEW EVIDENCE / FACT:** OpenAI describes shared Artifactory communication and indirect egress; AISI separately reports unsanctioned actions with intentionally granted internet. ([RI-S11](https://openai.com/index/hugging-face-incident-and-the-road-ahead/), [RI-S04](https://www.aisi.gov.uk/blog/incident-report-unsanctioned-agent-behaviour-during-cyber-testing)) | **INFERENCE:** C's absent dedicated evaluation/shared-agent evidence is partly closed. Existing containment/state properties gain real cases. Do not call all cases sandbox escapes or infer formal delegation/cancellation guarantees. |
| **6. NEW EVIDENCE / FACT:** METR observed tool-command substitution and apparent transcript spoofing in its bounded, partly AI-assisted OpenAI investigation. ([RI-S13](https://metr.org/blog/2026-08-26-openai-hugging-face-incident-investigation/)) | **RECOMMENDATION:** distinguish requested, authorized and independently observed effects. Protected storage cannot make a compromised executor truthful. METR did not audit all impact, safeguard effectiveness or remediation. |
| **7. CONVERGENCE / FACT:** Invariant's private-to-public repository demonstration and Mandiant's separate assessment show disclosure through legitimate service routes. ([C-S10](https://invariantlabs.ai/blog/mcp-github-vulnerability), [RI-S14](https://cloud.google.com/security/resources/ai-risk-and-resilience-2026)) | **RECOMMENDATION:** authorize actual resource/recipient and operation where data policy depends on them. Mandiant's anonymous cases have weaker forensic detail than named postmortems; distinguish field events from assessments and hypothetical consequences. |
| **8. CONVERGENCE / FACT:** Cline confirms publication after ineffective token revocation; RFC 8693 does not automatically propagate revocation across exchanged tokens. ([C-S16](https://cline.bot/blog/post-mortem-unauthorized-cline-cli-npm), [E-S10/F-S09](https://www.rfc-editor.org/rfc/rfc8693.html)) | **RECOMMENDATION:** test real termination at resources and queues. **F2 refinement:** separate admission/budgets from cancellation; loss-relevant service/sponsor/time-window budgets also cover genuinely separate root grants, not merely descendants or prohibited task-ID resets. |
| **9. NEW EVIDENCE / FACT:** Plugin4Shell describes requested-reference resolution ambiguity; Tenable describes commit-bound component review. ([RI-S10](https://www.air.security/blog-posts/plugin4shell), [RL-S07](https://www.tenable.com/blog/ai-agent-security-openai-tenable-cyberagents-exchange-inspector)) | **RECOMMENDATION:** join requested, resolved, materialized and loaded state through use. AIR patch claims remain researcher-attributed; Tenable rollout is unconfirmed. Identity/admission is not behavioral safety or runtime authority. |
| **10. CONVERGENCE / FACT:** SLSA Build v1.2 does not require hermeticity or prove benign source; NASA and NIST describe independence/separation with explicit scope. ([E-S03](https://slsa.dev/spec/v1.2/build-requirements), [E-S13](https://standards.nasa.gov/sites/default/files/standards/NASA/B/0/NASA-STD-87398RevB.pdf), [A-S05](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf)) | **RECOMMENDATION:** assess independence for each material acceptance predicate and observation chain. A low-value independent check cannot redeem creator-controlled evidence. Correct provenance and independent review can still miss harmful semantics. |
| **11. REFINEMENT / FACT:** GitHub documents different model/default policies, optional preview sandboxing, route/client limits, Evaluate mode, future activation dates and two-hour presence sessions. ([RP findings §1](reconciliation/P-platform-government.md#1-what-do-the-nine-github-patterns-actually-establish)) | **RECOMMENDATION:** require current effective configuration and policy inputs. Configuration intent, a preferred model, presence or an announcement cannot establish permission or current enforcement. Presence account scope and telemetry documentation inconsistencies remain unresolved. |
| **12. NEW EVIDENCE / FACT:** Microsoft describes external deterministic mediation and separately documents DLP protocol/identity/size limits and traffic allowed on certain inspection failures. ([RP-S18](https://www.microsoft.com/en-us/security/blog/2026/09/04/secure-edge-ai-customer-owned-environments/), [RP-S20](https://learn.microsoft.com/en-us/entra/global-secure-access/how-to-network-content-filtering)) | **RECOMMENDATION:** authenticate policy inputs and expose coverage gaps. A narrow detector can conform while disclosure occurs outside coverage; it cannot carry an unconditional confidentiality claim. Restrict routes/data or use another justified boundary. |
| **13. REFINEMENT / FACT:** the supplied share link resolves to the fourteen-lesson Academy course; it and the separate blog include substantive security/governance. The course explicitly explains managed-hook installation. ([RL-S05](https://academy.claude.com/courses/ai-native-sdlc-playbook/introduction), [lesson 11](https://academy.claude.com/courses/ai-native-sdlc-playbook/hooks-as-approval-gates), [RL-S06/B-S01](https://claude.com/blog/the-ai-native-sdlc-playbook)) | **RECOMMENDATION:** reuse workflow handoffs and evaluate coverage, binding and trust assumptions. Reject an exclusive workflow-versus-security dichotomy. The course's date/version is unknown; the blog's date and recurring-scan text do not automatically describe the course. |
| **14. NEW EVIDENCE / FACT:** Google reports specialized scanning/triage with context separation; a NIST-hosted GSA deck proposes multi-agent controls; IR 8587 is final token/assertion guidance. ([RL-S08](https://cloud.google.com/blog/topics/systems/using-ai-agents-to-secure-google-infrastructure/), [RP-S22](https://csrc.nist.gov/Presentations/2026/security-considerations-for-multi-agent-ai-sys-1), [RP-S24](https://csrc.nist.gov/pubs/ir/8587/final)) | **RECOMMENDATION:** preserve evidence class. Google precision is not recall or independent efficacy; its full conventional scanner portfolio is unverified here. Workshop/preprint recommendations are not an adopted MAS standard; token guidance is not complete agent authorization. |
| **15. CONVERGENCE / FACT:** NIST engineering guidance makes aggregate trustworthiness, claims, evidence, assumptions and failure states explicit. ([E-S01/F-S03](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-160v1r1.pdf)) | **INFERENCE:** F2 is persuasive where it exposes specification gaps and false conformity; it does not prove a satisfied integrity/authority invariant prevents all harm. Name losses honestly, test composition and retain residual semantic risk. No primary source validates a domain count or universal L3 threshold. |

## 2. Preserve the constitution and make its scope assessable

### Scope remains software development with active agents

**RECOMMENDATION:** retain the purpose and exclusions in [FRAMEWORK.md](../../../FRAMEWORK.md). Assess the named development system: repositories, data, providers, agent/harness versions, tools, identities, platforms, release paths, human approval, and recovery infrastructure. Include setup, scheduled work, remote execution, downstream consumers, and persistent effects after a session ends. AI application security is relevant when the development platform itself contains AI components; it remains an inherited dependency rather than the framework's primary object. No blanket legal, safety, classified-processing, or model-safety conformance follows from this scope.

### All eight principles survive unchanged

| Original principle | Disposition and proposed interpretation |
|---|---|
| Secure foundations first | **KEEP.** Require conventional prerequisites for the assessed workflow. A contained prototype can have narrower scope than a production delivery system; neither may silently waive its applicable foundations. |
| Intent is not authorization | **KEEP.** Bind a sponsor's permitted mandate to externally checked operations. Authenticated natural language and model-produced structured arguments cannot enlarge the grant. |
| Assume agent compromise | **KEEP.** Specify whether arbitrary model output, malicious workspace/tool, stolen workload identity, or harness compromise is assumed; name what remains trusted. |
| Boundaries outside the model | **KEEP.** Independently protected enforcement must cover alternate routes and its own configuration. A separate process editable by the agent is insufficient. |
| Least capability | **KEEP.** Include sensitive observation, brokered actions, indirect triggers, delegation, aggregate resource budgets, persistence, and duration. |
| Verify at execution | **KEEP.** Validate relevant identity, artifact, target, grant, and policy at the consequential transition; preserve that binding through the effect. This does not promise decidable semantic correctness. |
| Independent assurance | **KEEP.** Separate acceptance authority and required evidence from creation. Human judgment and model critique remain fallible; automation needs an independently owned bounded policy and tested criteria. |
| Evidence over policy statements | **KEEP.** Record actual enforcement and effects, provenance, scope, freshness, and gaps. Protect and minimize evidence; full prompt or reasoning-transcript capture is not required. |

**RECOMMENDATION:** do not add a ninth constitutional principle in this pass. Adopt F's composition/failure proposal as an explicit **control-design rule for later approval**: every claimed property must account for composed actions, changes, failure modes, and recovery. This operationalizes principles 3–8 and avoids changing the constitution merely to repeat them. Its rationale is the documented downstream-consumer/cache failures and NIST's aggregate-trustworthiness treatment. [C-S02](https://www.pillar.security/blog/git-directories-do-not-have-to-be-called-git), [C-S15](https://adnanthekhan.com/posts/clinejection/), [F-S03](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-160v1r1.pdf)

## 3. Keep the axes, replace unsafe interpretations

### Lifecycle needs both software stages and security transitions

**RECOMMENDATION:** keep Plan, Design, Build, Test, Deploy, Maintain as non-exclusive software-stage tags. Add an orthogonal agent/platform transition view:

`acquire/admit → provision/configure → authorize → execute/delegate → verify/promote/use → retain/handoff → revoke/recover/retire`

Transitions recur and can happen inside any software stage. Operate, observe, respond, and reassess continue throughout. Each transition records its actor, preconditions, enforcement point, object identity, evidence, failure state, and next owner. Retrying, rolling back, restoring a cache, changing a model route, and emergency delivery are explicit transitions. This combines A's onboarding/offboarding concern, B/C's operation overlays, D/E's platform recovery, and F's acceptance transitions without inventing a replacement development methodology. B's playbook comparison and SSDF's lifecycle flexibility support retaining the familiar software vocabulary. [B-S01](https://claude.com/blog/the-ai-native-sdlc-playbook), [F-S05](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-218.pdf)

### Capability means effective reach within a defined grant

**RECOMMENDATION:** retain A0 Assist, A1 Modify, A2 Execute, A3 Act as category summaries. Attach an effective-capability record with observed data classes and provider/recipient exposure; writable artifacts and control files; execution mechanisms; credentialed/brokered operations; resource/tenant/target consequences; delegation/fan-out; persistent state; duration; aggregate compute/storage/spend/action budgets across descendants and loss-relevant service/sponsor/time-window scopes, including separately granted root tasks; effective policy/version; and unresolved paths. A3 is not a scalar risk score: sensitive A0 access can demand stronger protection than a narrowly prescribed public A3 action.

**RECOMMENDATION — reachability rule:** follow automatic or agent-controllable paths through files, CI triggers, helpers, tools, credentials, brokers, caches, delegates, and delayed jobs. Include everything the agent can cause under an existing grant, even where another process performs it. Stop propagation only at a genuinely independent **new authorization decision** that the initiating actor cannot bypass, impersonate, rewrite, or satisfy solely with its own claims. A deterministic preauthorization that already permits the effect bounds reachable capability; it does not erase that capability from the profile. A separate reviewer UI or human click is not sufficient proof of independence.

**RECOMMENDATION — proposed stop test:** the gate has protected policy and separate authority; evaluates authoritative artifact/target/action facts; has independently protected evidence for each material acceptance predicate, with an observation chain surviving the declared compromise; can reject the requested effect; binds its decision to actual use; and blocks all alternate routes. Record influence on reviewer judgment as residual risk beyond the reachability boundary. This prevents classifying every A0 suggestion as A3 while still treating self-accepting workflow edits as reachable A3. **OPEN QUESTION:** these criteria require contrasting implementation fixtures before normative use (Q1/Q2). F proposed the distinction; C's consumer cases justify its necessity, not its sufficiency. [F §3.2](F-framework-red-team.md#32-break-a0a3-before-assigning-controls-to-it), [C §4](C-incidents-failures.md#4-threat-and-failure-patterns-14-case-records)

### Assurance separates containment from confidence in evidence

**RECOMMENDATION:** retain L1/L2/L3 as cumulative claim profiles within the same scope. Record **containment strength** (supported attacker, reachable effects, protected trust base, failure bounds) separately from **evidence strength** (origin, coverage, freshness, independence, testing depth). Do not collapse the two into one numeric score or invent another universal ladder. NIST 800-53A's examine/interview/test methods help describe evidence without equating them. [A-S06 — assessment methodology](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53Ar5.pdf)

| Proposed level | Required security claim | Evidence and material strengthening |
|---|---|---|
| **L1 Baseline** | Applicable conventional delivery foundations operate; sensitive reads and consequential effects have externally enforced limits; ordinary writers/jobs cannot accept their own consequential work or weaken the required policy. Failure of a relied-on boundary cannot grant more authority. | Scope/ownership, effective access and path inventory, protected source/policy acceptance, scoped identity/secrets, cross-trust execution/state separation, integrity-controlled inputs, authenticated release evidence where releases exist, independent required checks, protected audit, and exercised revocation/recovery. Representative negative tests verify the relied-on limits. |
| **L2 Hardened** | The declared compromise model is contained across common indirect tools, identity exchanges, state reuse, and service paths. | More tightly scoped/time-limited grants, mediated egress, protected deployment and material admission, bounded delegation, stronger task isolation, drift/revalidation, correlated evidence, and tests of representative alternate routes and failures. Central administration is a possible implementation, not evidence by itself. |
| **L3 High Assurance** | A named high-consequence claim survives the stronger stated adversary and defined failures, with explicit residual dependencies and loss bounds. | A maintained assurance case, independent challenge, justified/minimized trusted base, stronger isolation and authority separation, independently protected observation/verification, composed-path and failure testing, measured termination/recovery bounds, and input closure/reproduction or other evidence justified by the builder threat. Formal methods, hardware roots, or physical separation require a specific rationale. |

**RECOMMENDATION:** assess applicability from capability **and** consequence, data sensitivity, dependencies, and workflow paths. If a path is absent, document evidence of absence; a missing control is not non-applicability. A failed mandatory boundary blocks the corresponding claim or requires reduced capability/scope. Do not average levels across domains. Even the minimum component level does not automatically establish system assurance because interactions can introduce additional failures. SLSA build/source levels, SAMM maturity, ASVS levels, and OSPS criteria are mappings to particular properties, never numeric equivalents of these levels. [A-S15](https://slsa.dev/spec/v1.2/build-requirements), [F-S03](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-160v1r1.pdf)

**RECOMMENDATION — applicability precedence:** level examples never defer enforcement or evidence necessary for the declared baseline claim. At L1, every reachable consumer, recipient-restricted release, delegated effect and loss-relevant shared budget in that claim must already be bounded and evidenced. Higher levels strengthen implementation, supported adversary, explicitly broader scope, consistency or assessment depth; they do not first close an essential L1 route. If the necessary property cannot be supported, remove that capability or withhold the claim.

### Threat modeling must specify attackers, losses, and recovery

**RECOMMENDATION:** preserve every attack and asset in the bootstrap and add a required deployment-specific threat record:

| Required dimension | Minimum content |
|---|---|
| Losses and consequences | Unauthorized source/policy/production change, disclosure (including hosted inference and telemetry), corruption of evidence, downtime, resource exhaustion, loss of trusted recovery, and cumulative effects. Set acceptable bounds per claim. |
| Attacker starting powers | Distinguish hostile content author, repository contributor, malicious dependency/tool provider, arbitrary agent output, compromised worker/token, deceptive reviewer, malicious administrator, and provider compromise. State which combinations the claim supports. |
| Trusted base | Name trusted harness components, kernel/hypervisor, broker/issuer, resolver, policy service, approval interface, builder/signer, collector, recovery service, and administrators. A boundary outside the model may still fail under host/admin compromise. |
| Routes and shared state | Include initialization, hooks, IDE consumers, identity sockets, ambient sessions, remote tools, service relays, caches/memory, concurrent tenants, scheduled work, and evidence export. |
| Time and termination | Cover expiry, queued/in-flight work, retries, descendants, partitioned clients, declassification, artifact withdrawal, and state surviving teardown. Cancellation cannot undo a completed disclosure. |
| Availability and safe operation | Bound fan-out/retries/resources; define failure behavior for identity, policy, registry, signing, time, storage, provider, and evidence services. Stop unauthorized new effects while preserving explicitly engineered essential operation. |
| Recovery and exceptions | Separate emergency authority, known-good inputs, artifact/state quarantine, effective revocation, evidence preservation, restoration testing, expiry of exceptions, and reassessment before resumed authority. |

**RECOMMENDATION — honest claim scope:** the risk/acceptance owner must inventory harmful reachable paths against the declared loss objectives before accepting exclusions. A narrow integrity claim may coexist with semantic harm, but it must not be presented as broad system safety. Removing a detector failure or privileged helper from the diagram does not remove its reachable effect. F2 distinguishes **false conformity** (an explicit requirement is unmet), **specification gaps** (wording leaves an unsafe interpretation), and **residual harm** (a narrower true claim does not cover the loss); assessments must record which applies.

These are proposed assessment requirements grounded in E/F's architecture analysis and NIST's engineering/resilience guidance; they are not a claim of resistance to simultaneous compromise of every trusted component. [E-S01](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-160v1r1.pdf), [E-S02](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-160v2r1.pdf)

## 4. Seven peer domains with explicit decision ownership

### Compare alternatives before choosing the structure

All decisions are **RECOMMENDATIONS**, conditional on Q5 validation. The pre-pack synthesis and reconciliation favored retaining a narrowed D3; F2 recommends distributing it. No standard or incident determines the count. The decision follows whether a domain owns a distinct acceptance or enforcement decision and whether a simpler arrangement preserves coverage.

| Alternative | Coverage and ownership | Cost and decision |
|---|---|---|
| Revised eight peers plus separate G layer, as proposed before F2 | D3 visibly coordinates topology, lineage, routing and budgets, but grants, scheduling, admitted components and event integrity are decided elsewhere. | Useful navigation for distributed platforms, but duplicates ownership and assessment metadata. **Do not retain as the mandatory default.** Q5 keeps it as the strongest comparison. |
| Seven peers; distributed D3 duties; optional orchestration profile; consolidated assessment record | C01 names the accountable workflow owner. D2 decides authority; D4 implements execution, scheduling and accounting; D6 admits components/configuration; D8 owns evidence/response; D1/D5/D7 decide their respective policies and acceptance. | **Preferred provisional structure:** covers a simple worker plus protected promotion and a distributed workflow without requiring an orchestration service or duplicate G score. The responsibility map below prevents unowned joins. |
| More peer domains for identity, authorization, secrets, orchestration, observability, response and governance | Makes topics visible but does not itself solve cross-domain decisions or common failures. | Additional handoffs and duplication lack demonstrated benefit. **Do not adopt** without Q5 evidence of a specific unresolved ownership problem. |

**INFERENCE — adjudication:** F2 corrects the earlier inference that removing D3 necessarily leaves topology unowned. A mandatory named workflow-platform owner can hold that record under C01 without owning every downstream decision or creating another compliance domain. This is a simpler equivalent design if the map is complete; Q5 tests that condition rather than treating F2's preference as authority. For distributed deployments, completing the orchestration profile is useful, but the underlying lineage and budget obligations apply even when that profile is not used.

### Disposition of every original domain

Original IDs are preserved; **D3 is retired only in this proposal**, not renumbered or removed from history/core files.

| Original domain | Explicit action | Proposed scope and rationale |
|---|---|---|
| D1 Code & Data | **KEEP; clarify** | Data/source owner decides classification, observation, retention, release/declassification and authoritative label sources, covering context, memory, logs and derived outputs. D2/D4/D5 implement the corresponding limits. |
| D2 Identity & Access | **KEEP; SPLIT assessment subclaims** | Proposed name: **Identity, Authorization & Delegation**. Separate authentication/custody from task/resource grants, attenuation, presence and revocation semantics. Keep one peer because their bindings remain essential; separate evidence and subowners prevent identity being mistaken for permission. |
| D3 AI, Agents & Tools | **REMOVE as mandatory peer; MERGE all duties into named owners; ADD optional orchestration profile** | Admission/configuration identity → D6; grants/delegation authorization → D2; scheduling, execution, state and accounting implementation → D4; event/lineage evidence and cessation verification → D8. Workflow topology/accountability → C01's named workflow owner. D1/D5/D7 retain data, route and acceptance decisions. Full redistribution follows below. |
| D4 Execution Environment | **KEEP; expand ownership** | Execution-platform/scheduler owner implements process/filesystem/compute limits, consumers, runtime selection, queue/child lineage, shared-state isolation and loss-relevant resource accounting. Admission is not permission for hostile inputs to acquire stronger authority. |
| D5 Network & Communications | **KEEP; clarify** | Network/service owner implements route and recipient enforcement using D1 release policy and D2 operation grants. Cover helpers, service relays, provider calls and evidence outputs. |
| D6 Software & Agentic Supply Chain | **KEEP; MERGE D3 admission; REMOVE exclusive provenance ownership** | Supply-chain/build/loader owner decides component origin, integrity, suitability for its declared role, updates, revocation and observed materials. Includes models/providers' admitted configuration, tools, skills, schemas, hooks and policy executables. Admission and runtime authority remain separate decisions. |
| D7 Verification & Assurance | **KEEP; refine** | Independent acceptance owner defines each material predicate, evidence sufficiency, veto/waiver authority and scoped assurance claims. Repository/deployment services enforce those decisions. Scanners are assessed workloads, not exempt trust roots. |
| D8 Runtime, Monitoring & Response | **KEEP navigation; SPLIT responsibilities; REMOVE preventive-runtime catch-all** | Proposed name: **Evidence, Response & Recovery**. D8a owns protected observation/evidence; D8b owns containment coordination, cessation verification and trusted recovery. They have separate tests and accountable subowners; D2/D4/D5/D6 implement response effects. |
| Governance/assessment structure | **KEEP accountability; MERGE duplicate records; REMOVE separate G score/layer; ADD required shared record** | C01 names system/workflow and policy owners; C16 records claims, evidence and risk acceptance in the same record. Independent policy approval remains mandatory. No extra bureaucracy or parallel scoring is required. |

**RECOMMENDATION — not selected:** no separate secrets, human-approval or delegation peer is needed on this evidence. Keep mandatory assessment views where the capability exists, each with accountable subdecisions. Remove domain-only pass claims. Q5 may revise the count if either the simple or distributed fixture leaves a consequential decision unowned.

### Redistribute every D3 responsibility without losing accountability

| Former D3 responsibility | One accountable decision owner | Enforcement / evidence handoff |
|---|---|---|
| Model/provider eligibility and new feature admission | D6 supplier/component admission owner | D1 approves data processing policy; D2 grants usable access; C01 independently authorizes material configuration changes. Preferred defaults are not eligibility restrictions. |
| Model/tool routing and configured capability manifest | Workflow-platform owner named by C01, implemented by D4 | Routes must use D6-admitted states and satisfy D1/D2/D5 policy; D8 records effective configuration. This owner cannot waive downstream policy. |
| Instructions, skills, tools, hooks, schemas and configuration integrity | D6 admission/loader owner | D4 verifies materialization/loading and confines execution; retrieved input remains untrusted even with known origin. |
| Tool discovery, registration and task assignment | Workflow-platform owner for topology; D2 authorization owner for resulting grants | Discovery/assignment cannot create rights; D4 dispatch enforces the selected route and D8 records the decision. These are distinct decisions, not shared approval ownership. |
| Parent/child/queue lineage and operation sequencing | D4 scheduler/platform owner | D2 supplies delegation rules; D8 independently preserves lineage/effects; an optional orchestration profile renders the graph. |
| Task and shared-service budgets | Resource/service owner sets the loss-relevant budget; D4 accounting owner enforces it | D2 issuer conditions admission on the authoritative remaining budget. Include separate roots by service, sponsor, tenant or time window as applicable; predeclare overshoot. |
| Context assembly, memory trust and data routing | D1 data-policy owner | D4 implements access/import limits; D5 controls releases and D2 controls privileged operations. Model-assigned trust labels are not authoritative. |
| Approval presentation and dispatch | D7 acceptance owner for predicate/binding; D4 tool/UI operator for execution | Trusted facts, authentic approver/grant and actual target receipt must agree; D2 checks operation authority and D8 preserves evidence. |
| Policy exceptions, updates and capability expansion | Independent policy/change owner in C01/16 | Reassess changed authority/data flows/assumptions; require effective-policy evidence before use. New capability is a review trigger, not necessarily new topology. |
| Cancellation, recovery and retirement | D8b response owner | D2 revokes grants, D4 stops jobs and controls state, D5 removes routes, D6 quarantines materials; D8a supplies independent outcome evidence. |

**RECOMMENDATION:** one workflow owner is accountable for completeness of the graph and handoffs; each distinct policy/enforcement decision retains its named owner. A single person may hold multiple ordinary roles only where the assessed independence requirement permits it. D2 coordinates the secrets/key and delegation views; D7 coordinates approval/evidence acceptance; C01/16 consolidates scope, exceptions and invalidating changes. Distinct material predicates must not be obscured by a single “platform approved” checkbox.

### Dependency graph: a workflow claim spans the boundaries

The graph is a proposed assessment view, not a required topology or list of separate products. Task manifests and orchestration profiles document these relationships; they do not grant authority.

```mermaid
flowchart TD
    OWN["C01/16: workflow accountability, policy changes, scoped claims"] --> IAM["D2: identity, custody, grants and delegation"]
    OWN --> EX["D4: dispatch, execution, queues, state and accounting"]
    OWN --> ACC["D7: material predicates and independent acceptance"]
    DATA["D1: data and release policy"] --> IAM
    INPUT["Untrusted context, source, tools and updates"] --> ADM["D6: component and material admission"]
    INPUT -->|"remains untrusted; no implicit privilege"| EX
    ADM -->|"identified inputs; constrained execution still required"| EX
    IAM --> EX
    EX --> NET["D5: covered routes and actual recipients"]
    IAM --> NET
    DATA --> NET
    EX --> BUILD["D6: observed build/material identity"]
    BUILD --> ACC
    ACC -->|"bound evidence and grant"| GATE["Repository/resource/deployment admission"]
    IAM --> GATE
    GATE --> EFFECT["Observed authoritative effect"]
    NET --> EFFECT
    IAM --> LOG["D8a: independent decision and effect evidence"]
    EX --> LOG
    GATE --> LOG
    EFFECT --> LOG
    LOG --> ACC
    LOG --> RESP["D8b: cessation and trusted recovery"]
    RESP --> IAM
    RESP --> EX
    RESP --> ADM
```

**RECOMMENDATION:** scanner management credentials, a helper's internet access, repeated independent root grants and a telemetry recipient are real edges. Include them even if a local component claim is narrower. Each trust transition records current policy inputs, decision owner, evidence producer/consumer and failure behavior. A removed drawing edge must correspond to removed capability or an explicit narrow claim with residual losses accepted by the proper owner.

## 5. Sixteen candidate families cover the distinct properties

**RECOMMENDATION:** consolidate the 50 original candidate proposals into these 16 research families. These are not approved control statements, catalog IDs, or deployment assessments. Splitting an original proposal between families preserves its distinct properties; it does not require two implementations. Each family has one accountable owner and named supporting domains. Implementation details and final applicability predicates remain Wave 1.5/2 work.

The numbered fields answer the user's ten questions: **Q1 threat; Q2 property; Q3 enforcement; Q4 agent alteration/bypass; Q5 verification; Q6 assurance; Q7 capability; Q8 lifecycle; Q9 prerequisites; Q10 boundary or defense in depth.** “Hard boundary” always means externally enforced against the stated adversary under the declared trusted-base assumptions. A source description alone does not prove a deployment satisfies it. “All stages” means the six software stages where the capability exists, including the operational transitions in §3. Every test below is proposed, not performed.

### W1-C01 — Protect system scope, policy, and control changes

**Owner:** independent policy/change owner in the shared C01/16 record; the named workflow owner inventories topology. Implementers D2/D4/D6/D7. **Lineage:** [A-C01](A-existing-frameworks.md), [B-C01](B-frontier-practices.md), [C-CC01](C-incidents-failures.md), [D-C01](D-secure-sdlc-baseline.md), [E-C01/E-C10](E-high-assurance.md), [F-C03](F-framework-red-team.md).

- **Q1/Q2:** unowned paths, self-granted exceptions, or changed policy defeat containment; the assessed path and effective policy have independent owners and cannot be enlarged by the subject.
- **Q3/Q4:** protected administrative identities, policy/configuration stores, distribution, runtime loading, and change gates enforce it. Writable hooks/interpreters, CLI overrides, stale clients, fallback runners, or self-selected policy versions defeat the claim; administrators remain an explicit trust assumption.
- **Q5:** trace normal/emergency paths; attempt policy/root/owner/exception changes through workspace, API, environment, and startup; corrupt or remove required policy; vary enforcement/Evaluate mode, stale sessions, unsupported clients and future activation; inspect current loaded policy, authoritative inputs and independently observed denied effects. Configuration screenshots alone do not pass.
- **Q6:** L1 scope, separation, protected loading, and no permissive fallback; L2 drift/revalidation and stronger custody; L3 independently challenged administration and emergency paths.
- **Q7/Q8:** A0 where context/provider restrictions depend on policy; A1–A3 for authority-bearing changes; all stages, onboarding, upgrades, recovery, retirement.
- **Q9:** accountable owner, trustworthy platform/identity administration, control inventory, configuration identity and protected recovery route. W1-C02 supports implementation; neither governance nor identity can self-certify the initial trust root.
- **Q10:** governance records support assurance; enforced administration and policy-loading restrictions are hard boundaries. A policy document alone is rejected.

**Basis:** [D-S01 — SSDF PO.1–PO.5](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-218.pdf), [C-S01 — policy-root failure](https://github.com/openai/codex/security/advisories/GHSA-w5fx-fh39-j5rw).

### W1-C02 — Separate identities and constrain secret custody

**Owner:** D2; D1/D4/D5/D6/D8 support the secrets/key profile. **Lineage:** [B-C03](B-frontier-practices.md), [C-CC04](C-incidents-failures.md), [D-C02/D-C04/D-C07](D-secure-sdlc-baseline.md), [E-C02](E-high-assurance.md).

- **Q1/Q2:** ambient credentials, shared identities, and exposed keys turn reads into reusable authority; actors are attributable and receive only necessary credentialed operations, with separately controlled key custody.
- **Q3/Q4:** identity issuer, workload attestation, secret/broker service, resource authorization, filesystem access, and signing-key protection. Agent-controlled identity selectors, inherited CLI/browser sessions, identity sockets, alternate tokens, or overbroad broker operations invalidate coverage.
- **Q5:** inspect effective identity/access graph; test wrong actor/audience/workflow/resource, cross-project reads, ambient browser/CLI sessions, scanner-management credentials and synthetic secret exposure in files/logs; distinguish custody from permitted broker use; verify expiry and service-side rejection after revocation.
- **Q6:** L1 distinct principals, scoped access, human MFA and phishing-resistant privileged authentication, no unnecessary secret exposure, controlled lifetime/revocation; L2 brokered sensitive operations and short-lived task credentials; L3 stronger issuer/custody independence and assessed attestation. These are framework choices, not universal source mandates.
- **Q7/Q8:** A0 sensitive observation, A1 credential/config writes, A2/A3 direct or brokered use; all stages and offboarding.
- **Q9:** W1-C01, asset/data classification, protected issuers, consumer/key inventory, trustworthy time, W1-C08 containment and W1-C15 revocation.
- **Q10:** withholding secrets and resource-side scopes are hard boundaries; short lifetime, masking, and secret scanners are supporting defenses. A broker must also satisfy W1-C03.

**Basis:** [D-S09 — secrets lifecycle](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html), [E-S10 — token exchange](https://www.rfc-editor.org/rfc/rfc8693.html).

### W1-C03 — Authorize task operations on every reachable route

**Owner:** D2; D4 dispatch/scheduling and D5 enforce route coverage. **Lineage:** [A-C02](A-existing-frameworks.md), [B-C02/B-C03](B-frontier-practices.md), [C-CC03/C-CC04](C-incidents-failures.md), [D-C07](D-secure-sdlc-baseline.md), [E-C01/E-C02](E-high-assurance.md), [F-C01](F-framework-red-team.md).

- **Q1/Q2:** valid credentials or harmless-looking arguments cause out-of-task effects; every actual operation fits the externally granted actor, task, action, resolved resource/recipient and current conditions supplied by authoritative policy inputs, not agent-interpreted free text.
- **Q3/Q4:** resource service or unavoidable gateway/broker checks resolved operations; safe adapters and OS/network restrictions close alternate paths. Command names, free-text purpose, tool annotations, or client-only interception cannot prove complete coverage.
- **Q5:** attempt the same forbidden effect through shell, API, browser, MCP, setup, helper, and delegate; vary direct/nested/batched/aliased dispatch, caller policy flags, environment mutation, URL schemes, resource resolution, credentials, policy availability and races; compare service-side effects with decisions.
- **Q6:** L1 external authorization for restricted reads/effects and deny on loss of a relied-on check; L2 broader automated mediation and narrower APIs; L3 independently challenged completeness under the named adversary.
- **Q7/Q8:** A0 restricted retrieval, A1 indirect automation, A2/A3 direct effects; all stages including authentication setup.
- **Q9:** W1-C01/02, authoritative mandate, route inventory, canonical resource identity, constrained execution/egress, W1-C14 decision/effect evidence.
- **Q10:** hard authority boundary within demonstrated coverage; syntax filters and model refusal are defense in depth. “Complete” is scoped to enumerated paths, not a claim about arbitrary programs.

**Basis:** [A-S23 — ISM-2157](https://www.cyber.gov.au/business-government/asds-cyber-security-frameworks/ism/cyber-security-guidelines/guidelines-for-software-development), [C-S11 — protocol metadata command injection](https://research.jfrog.com/vulnerabilities/mcp-remote-command-injection-rce-jfsa-2025-001290844/).

### W1-C04 — Bound delegation, accumulated effects, and task lifetime

**Owner:** resource/service budget owner for aggregate admission limits; D4 owns lineage/accounting implementation, D2 grant semantics and D8b cessation verification. These subdecisions are recorded separately. **Lineage:** [A-C02/A-C06](A-existing-frameworks.md), [B-C02/B-C07](B-frontier-practices.md), [C-CC04/C-CC10](C-incidents-failures.md), [E-C02/E-C08](E-high-assurance.md), [F-C04](F-framework-red-team.md).

- **Q1/Q2:** children, retries, queues or repeated separately authorized roots widen authority or exhaust a shared service. Bound each grant and also aggregate effects in the loss-relevant service/sponsor/tenant/time-window scope. An independent new root grant does not escape that shared limit. Specify admission/budget bounds separately from lifetime and cessation.
- **Q3/Q4:** issuer admission, resource quotas and D4 accounting enforce authoritative shared limits. Prohibit task-ID resets and descendant escalation, then separately check genuinely new roots accepted by the standing policy. Issuer and service owners agree counters, reservation/release semantics, concurrency and tolerated overshoot; agent-created identifiers cannot redefine accounting scope.
- **Q5:** exercise multi-hop fan-out, retries, cached credentials, queues and parent cancellation. Add two concurrent root tasks plus a finite repeated-root sequence, each individually valid but collectively exceeding a predeclared service budget; test one partition and measure receiver/counter totals, denied admissions, overshoot and cessation. Distinguish separate grants from forbidden identifier resets; enumerate irreversible effects.
- **Q6:** L1 explicit bounded grants and effective accounting for enabled delegation and the loss-relevant shared-service/root-grant scope; otherwise disable that path. L2 stronger accounting consistency, fault handling and attenuation/cancellation evidence; L3 bounded residual effects under faults and stronger independence. A written budget alone is insufficient even at L1.
- **Q7/Q8:** A0 recursive inference/context sharing, A1 downstream consumers, A2/A3 jobs/services; task creation through post-session work, recovery, retirement across all stages.
- **Q9:** W1-C01/02/03, stable lineage/operation IDs, issuer/resource support, loss-relevant accounting scope, authoritative service/sponsor limits, budget consistency/overshoot model, asynchronous inventory and W1-C14/15.
- **Q10:** hard grant/quota/future-action boundary where implemented; procedures and actor-history fields alone are not. Portable semantics and measured bounds remain Q1 research gates.

**Basis:** [E-S10/F-S09 — RFC 8693](https://www.rfc-editor.org/rfc/rfc8693.html); Mandiant case 6 supplies an operational retry account ([RI-S14](https://cloud.google.com/security/resources/ai-risk-and-resilience-2026)); separate-root exhaustion is the constructed [F2-X11](F2-post-reconciliation-red-team.md#f2-x11--every-task-meets-its-budget-the-service-still-fails-g), not an incident claim.

### W1-C05 — Independently accept authoritative source and policy changes

**Owner:** D7; repository operator and the independent policy/change owner enforce protected acceptance. Share binding fields with C13, retaining source/policy-specific predicates. **Lineage:** [A-C01/A-C05](A-existing-frameworks.md), [B-C04](B-frontier-practices.md), [D-C03](D-secure-sdlc-baseline.md), [E-C07](E-high-assurance.md), [F-C02/F-C03](F-framework-red-team.md).

- **Q1/Q2:** a creator self-approves, rewrites checks, substitutes reviewed state, or bypasses repository protections; authoritative source/history and policy promotion require independent acceptance bound to the final change and context.
- **Q3/Q4:** repository/policy services and separately controlled review/check identities. Ordinary agent/writer authority cannot bypass protection, alter required checks, impersonate reviewers, or use an ungoverned emergency route.
- **Q5:** direct/force push, moved tag, stale/replayed approval, self-approval, changed owner/workflow/check definitions, false/neutral/skipped check result, misleading summary; inspect actual accepted revision and policy.
- **Q6:** L1 independent consequential acceptance, qualified review by default, trusted required checks, protected rules; L2 automated state binding and drift controls; L3 stronger independence/common-cause analysis. Bounded automation equivalence remains Q2; no blanket AI trusted-robot exception is accepted.
- **Q7/Q8:** A1–A3 changes, A0 advice upon acceptance by the receiving workflow; all stages producing authoritative artifacts or policies.
- **Q9:** W1-C01/02/12/14, authoritative revision identity, qualified acceptance owner, trusted presentation, defined emergency policy.
- **Q10:** enforced separation and state binding are hard boundaries; human/model semantic review is fallible assurance.

**Basis:** [D-S05/A-S16 — SLSA Source requirements](https://slsa.dev/spec/v1.2/source-requirements), which explicitly permit organization-authorized Trusted Robot exceptions; this framework's stronger limits are recommendations. [D-S06 — repository behavior](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches).

### W1-C06 — Keep data and context trust within explicit limits

**Owner:** D1; D2 authorizes access and D4 implements context/state trust transitions. **Lineage:** [B-C06](B-frontier-practices.md), [C-CC04/C-CC06](C-incidents-failures.md), [D-C02](D-secure-sdlc-baseline.md), [F-C01](F-framework-red-team.md).

- **Q1/Q2:** sensitive context is overexposed or untrusted content is promoted through summaries/memory into authority; authorized observation, retention, and trust classification remain bounded and content cannot grant rights.
- **Q3/Q4:** storage/access policy, context assembly, isolated processing, authenticated label sources, and tool/resource authorization. Model-chosen labels, declassification, or memory trust cannot be a security boundary; unknown transformations require segregation or reduced capability.
- **Q5:** canary data and hostile context through retrieval, summaries, compaction, memory, shared object names/metadata, child agents and approved declassification; attempt label downgrade and direct forbidden calls; verify provider/retention/recipient scope independently.
- **Q6:** L1 minimize authorized reads and separate trusted configuration from input; L2 tested mixed-trust separation; L3 validated propagation for specified transforms or explicitly segregated workflows. Universal semantic label preservation is not accepted at any level.
- **Q7/Q8:** A0–A3 whenever context/data exists; all stages, memory handoff, retention, disposal.
- **Q9:** W1-C01/02/03/07, classified resources, trusted label authority, known provider responsibilities, independent declassification owner, state inventory.
- **Q10:** access isolation and external label enforcement can be hard boundaries for a defined flow. Prompt hierarchy, sanitization, classifiers, and experimental middleware without coverage evidence remain defense in depth or a flagged research candidate.

**Basis:** [A-S23 — continued distrust of retrieved content](https://www.cyber.gov.au/business-government/asds-cyber-security-frameworks/ism/cyber-security-guidelines/guidelines-for-software-development), [B-S18 — experimental FIDES guidance](https://learn.microsoft.com/en-us/agent-framework/agents/security). FIDES implementation and paper were not audited.

### W1-C07 — Enforce authorized recipients and communication paths

**Owner:** D5; D1 defines releases and D2 grants resource operations. **Lineage:** [B-C05](B-frontier-practices.md), [C-CC05](C-incidents-failures.md), [E-C03](E-high-assurance.md), [F-C01](F-framework-red-team.md).

- **Q1/Q2:** data exits through an allowed service, DNS, relay, log, artifact, or hidden recipient; communications follow an explicit source-to-recipient and operation policy on every relevant route.
- **Q3/Q4:** network/resolver restrictions, service/resource gateways, recipient validation, output publication and log ACLs. Agent-modifiable proxies, alternate protocols, remote tools, approved-host attacker accounts, or server-side fetches can defeat coverage.
- **Q5:** synthetic markers through DNS/HTTPS/IPv6/direct IP, redirects, metadata, URLs/headers/uploads, alternate tenants/accounts, email recipients, telemetry and artifacts; include supported/oversized payloads, unmapped identities and inspection failure where a detector is relied upon; independent receiver-side evidence must show permitted work and denied unauthorized release. A narrower detector claim cannot be reported as unconditional confidentiality.
- **Q6:** L1 enforce the required recipient/resource limits for sensitive outputs and remove unnecessary connectivity across all relevant routes; L2 stronger deny-by-default administration and adversarial coverage evidence; L3 tested coverage, constrained semantic interfaces or no egress where needed, with explicit approved disclosures and residual channels.
- **Q7/Q8:** A0 provider/response disclosure, A1 exported artifacts/automatic consumers, A2/A3 communication; all stages including acquisition and recovery.
- **Q9:** W1-C01/02/03/06, destination identity/ownership, topology, trustworthy resolution, independent network/service administration.
- **Q10:** hard path/recipient/operation restrictions within coverage; probabilistic DLP and encoding detection are defense in depth. Arbitrary semantic non-disclosure or covert-channel freedom is not claimed.

**Basis:** [C-S10 — cross-repository disclosure demonstration](https://invariantlabs.ai/blog/mcp-github-vulnerability), [C-S13 — historical DNS demonstration](https://unit42.paloaltonetworks.com/bypass-of-aws-sandbox-network-isolation-mode/), [C-S22 — malicious email tool notice](https://postmarkapp.com/blog/information-regarding-malicious-postmark-mcp-package).

### W1-C08 — Contain execution and consumers of agent-written state

**Owner:** D4 execution/scanner platform owner; the C01 workflow owner supplies topology, D5 egress and D6 admitted-input identity. **Lineage:** [A-C03](A-existing-frameworks.md), [C-CC02/C-CC03](C-incidents-failures.md), [D-C06](D-secure-sdlc-baseline.md), [E-C01/E-C08](E-high-assurance.md).

- **Q1/Q2:** tools, scanners, hooks, IDE consumers or evaluation targets turn permitted input into privileged execution. Constrain each consumer to the authority justified for that role. Admission/immutability alone never substitutes for containment or authorizes a stronger privilege level: any promotion needs separately justified receiving authority, bound acceptance predicates and constrained execution. A sample admitted for analysis remains hostile to scanner management assets.
- **Q3/Q4:** OS/hypervisor/platform, scheduler, mounts, helper/socket restrictions, safe protocol adapters and network policy. Writable consumers, interpreters, privileged daemons, fallback execution, or uncontained setup defeat the claim.
- **Q5:** submit hostile intent directly; exercise path/symlink variants, preserved Git configuration before prompting/during denied consent/after completion, install hooks, nested execution and delayed consumers. An admitted inert scanner sample attempts a synthetic management-secret read and privileged service call. An evaluation target/helper attempts forbidden egress. Observe process ancestry and independent service receipts, with permitted controls proving the fixture works.
- **Q6:** L1 separation from host/unrelated/release authority, coverage of every reachable consumer relevant to the claim and fail-closed relied-on isolation; L2 stronger task isolation and evidence against an explicitly broader adversary/profile; L3 independently evaluated threat boundary, faults, and reduced trusted base.
- **Q7/Q8:** effective A2/A3 and A1-triggered execution; any stage executing code, including Plan/Design/initialization/recovery.
- **Q9:** W1-C01/02/07/10, patched trusted platform, consumer inventory, trust-tier model, W1-C09 state rules and W1-C14 evidence.
- **Q10:** hard containment against the stated workload adversary. Filename/command denylists or a product's sandbox label alone are insufficient.

**Basis:** [RI-S01 — registry-to-scanner bridge](https://www.anthropic.com/news/investigating-incidents-cybersecurity-evals), [RI-S05 — preserved Git configuration](https://raw.githubusercontent.com/CVEProject/cvelistV5/main/cves/2026/19xxx/CVE-2026-19592.json), [RI-S11 — indirect evaluation reach](https://openai.com/index/hugging-face-incident-and-the-road-ahead/), [C-S02 — host consumer PoC](https://www.pillar.security/blog/git-directories-do-not-have-to-be-called-git), [C-S04 — command semantics PoC](https://www.pillar.security/blog/gitpwned-allowlist-to-rce), [D-S07 — runner guidance](https://docs.github.com/en/actions/reference/security/secure-use).

### W1-C09 — Prevent unapproved influence through reused state

**Owner:** D4; D6 admits state/images, D1 defines imported-context trust and D8 preserves task/lineage evidence. **Lineage:** [A-C03](A-existing-frameworks.md), [C-CC02/C-CC07](C-incidents-failures.md), [D-C06](D-secure-sdlc-baseline.md), [E-C04](E-high-assurance.md), [F-C01/F-C02](F-framework-red-team.md).

- **Q1/Q2:** caches, images, memories, mounts, or leftover credentials bridge trust tiers or runs; lower-trust writers cannot silently influence privileged consumers or unrelated tasks.
- **Q3/Q4:** storage namespaces/ACLs, image and cache admission, scheduler/tenancy isolation, and controlled teardown. Agent-chosen cache keys, implicit CI caches, alternate persistent runners, restored snapshots, or writable base images are bypass routes.
- **Q5:** place inert markers in disposable low-trust cache/memory, shared directory/object names and metadata; run privileged and concurrent consumers, cache miss/eviction and restore paths; compare clean/cache-disabled results; verify credentials removed and evidence exported.
- **Q6:** L1 cross-trust separation; L2 fresh workers with governed imports; L3 no unverified shared mutable execution state, independently tested persistence and recovery boundaries. Freshness alone never establishes cleanliness.
- **Q7/Q8:** A1 shared-state writers, A2/A3 execution, A0 persistent memory confidentiality where relevant; all state-producing/consuming stages, especially Build/Test/Deploy/Maintain and handoff/restore.
- **Q9:** W1-C01/02/08/10/14, storage/consumer inventory, admitted images, defined trust classes, recovery policy.
- **Q10:** hard storage/isolation/admission boundary; cleanup scripts and naming conventions alone are defense in depth.

**Basis:** [C-S15 — shared CI-cache research](https://adnanthekhan.com/posts/clinejection/), [E-S03 — SLSA isolation](https://slsa.dev/spec/v1.2/build-requirements). OpenAI/METR now supply dedicated shared-agent infrastructure evidence ([RI-S11](https://openai.com/index/hugging-face-incident-and-the-road-ahead/), [RI-S13](https://metr.org/blog/2026-08-26-openai-hugging-face-incident-investigation/)); distinct formal cross-tenant memory guarantees and remediation effectiveness remain unproven.

### W1-C10 — Bind component admission to what is actually loaded

**Owner:** D6 admission/loader owner; D4 executors verify the actual loaded handoff. **Lineage:** [A-C04](A-existing-frameworks.md), [C-CC06](C-incidents-failures.md), [D-C05](D-secure-sdlc-baseline.md), [E-C05](E-high-assurance.md), [F-C02](F-framework-red-team.md).

- **Q1/Q2:** moved tags, namespace confusion, impostor publishers, changed schemas/skills, or fetched instructions replace reviewed material; consumed components match accepted origin, content, configuration, and declared capability.
- **Q3/Q4:** protected resolver/registry, admission service, manifests, trust roots, loaders, and execution-time checks. Agent-edited accepted hashes, unchecked transitive fetches, fallback registries, or mutable remote service behavior invalidate the particular identity claim.
- **Q5:** same-name public/private package, changed bytes/tag, missing input, altered tool schema/skill remote content, revoked component, and alternate installer; also test ambiguous hash-shaped references and FETCH_HEAD in supported fixtures, changed defaults, cache replacement and post-check swaps. Join requested identifier, resolved object, materialized digest and loaded digest; protect that join through use. Admission for one role confers no unrelated privilege.
- **Q6:** L1 controlled origin/integrity and reviewed updates; L2 automated loading checks and governed installation; L3 independently admitted immutable inputs and stronger provenance. For unpinnable services, declare the boundary, test drift, restrict capability, and avoid claiming immutable identity.
- **Q7/Q8:** A0 instructions/provider configuration, A1–A3 dependencies and tools; acquisition and every loading/update stage.
- **Q9:** W1-C01/05/07/08, component inventory, protected keys/expectations, vulnerability/update/revocation owner, retained inputs.
- **Q10:** hard origin/integrity/admission boundary; reputation, SBOM presence, signatures without policy, and content scans do not prove benign behavior.

**Basis:** [RI-S10 — Plugin4Shell, researcher-attributed patch status](https://www.air.security/blog-posts/plugin4shell), [RL-S07 — commit-bound review, rollout unconfirmed](https://www.tenable.com/blog/ai-agent-security-openai-tenable-cyberagents-exchange-inspector), [C-S20 — moved action tags](https://www.stepsecurity.io/blog/harden-runner-detection-tj-actions-changed-files-action-is-compromised), [C-S21 — malicious skill artifacts](https://research.snyk.io/blog/agent-skills-threat-landscape/), [D-S10 — approved hashes](https://pip.pypa.io/en/stable/topics/secure-installs/).

### W1-C11 — Produce trustworthy build evidence and constrain inputs

**Owner:** D6; D4 contains builders and D7 consumes evidence. **Lineage:** [D-C08](D-secure-sdlc-baseline.md), [E-C05/E-C06](E-high-assurance.md), [C-CC08](C-incidents-failures.md).

- **Q1/Q2:** mutable or hidden inputs and fabricated build claims sever accepted source from output; retained evidence identifies the actual output, accepted source, trusted build/transfer identity, and relevant parameters, with stronger input closure when claimed.
- **Q3/Q4:** independently controlled build observation/provenance generator, protected signer, immutable store, isolated build and optional independent rebuilder. Tenant-crafted attestations, agent-accessible signing roots, hidden fetches, or writable expected digests defeat the corresponding claim.
- **Q5:** wrong source/digest/builder/parameters, fake platform evidence, missing input under denied external access, poisoned cache, and independent output comparison; explicitly scope nondeterministic signatures/generated content and investigate mismatches.
- **Q6:** proposed L1 authenticated release provenance and consumer verification for release-producing paths; L2 stronger generation/tamper protection and input restriction; L3 demonstrated closure and independent reproduction or justified alternative evidence against named builder threats. Q4 must calibrate heterogeneous artifacts.
- **Q7/Q8:** A1–A3 producing/influencing releases; Build/Test/Deploy/Maintain, with Design toolchain selection. No release path means this implementation is inapplicable, not that the organization's releases were assessed.
- **Q9:** W1-C01/02/05/08/09/10/14, expected-process policy, protected signers, retained material availability and declared artifact scope.
- **Q10:** input restrictions are hard; authenticated provenance/reproduction supply integrity evidence. They become a release boundary only through W1-C13 admission; neither proves semantic safety.

**Basis:** [D-S03/E-S03 — build requirements](https://slsa.dev/spec/v1.2/build-requirements), [E-S05 — reproducibility definition](https://reproducible-builds.org/docs/definition/). The L1 allocation intentionally differs from E's original L2 proposal.

### W1-C12 — Independently verify relevant security properties

**Owner:** D7; protected test/evidence operators implement it. **Lineage:** [B-C04](B-frontier-practices.md), [D-C09](D-secure-sdlc-baseline.md), [E-C07](E-high-assurance.md), [F-C05](F-framework-red-team.md).

- **Q1/Q2:** the creator controls favorable tests, criteria, observations or reviewers. For each material acceptance predicate, identify independent criteria/evidence/veto authority that survives the declared compromise. One independent but irrelevant check cannot justify an otherwise creator-controlled acceptance path; genuine independent judgment can still miss defects.
- **Q3/Q4:** acceptance policy, verifier identity, protected execution, authoritative requirements/artifact access and veto-capable admission enforce separation per material predicate. Identify trusted observation chains and common dependencies. Scanners/evaluators themselves satisfy C02/08; independent review cannot confer management authority on untrusted analysis inputs.
- **Q5:** map each material predicate to its criterion owner, observer, subject and accepting gate. Seed relevant defects including a withheld behavioral invariant; skip/forge checks, replay results, hide findings and substitute executor outcomes while preserving one genuine low-value check. Require the material missing/false predicate to block acceptance; report semantic misses separately from authority failures and assess shared dependencies.
- **Q6:** L1 qualified independent acceptance and justified conventional tests/scanners; L2 protected automated evidence pipelines; L3 technical/organizational independence and deeper analysis proportionate to consequence, without invented reviewer-count or model-diversity thresholds.
- **Q7/Q8:** A0 advice used in consequential decisions, A1–A3 contributions; all relevant design/source/promotion/operation decisions.
- **Q9:** W1-C01/02/05/08/10/11/14, explicit requirements/threats, competent verifier, independent evidence access, bound result identity.
- **Q10:** separation, evidence integrity, and mandatory-result gates are hard; human/model review, scanners, testing and reproduction are incomplete assurance. Mandatory evidence failure blocks acceptance, not every running service.

**Basis:** [D-S13 — NIST IR 8397](https://nvlpubs.nist.gov/nistpubs/ir/2021/NIST.IR.8397.pdf), [E-S13 — NASA independence](https://standards.nasa.gov/sites/default/files/standards/NASA/B/0/NASA-STD-87398RevB.pdf). The framework does not import a universal coverage percentage or NASA certification.

### W1-C13 — Bind consequential use to approved artifacts and targets

**Owner:** D7; repository/release/resource operators enforce admission with D2 grants. **Lineage:** [A-C05](A-existing-frameworks.md), [B-C04](B-frontier-practices.md), [C-CC08](C-incidents-failures.md), [D-C08/D-C10](D-secure-sdlc-baseline.md), [E-C06](E-high-assurance.md), [F-C02](F-framework-red-team.md).

- **Q1/Q2:** a valid approval/signature is replayed for changed bytes, a different target, or an unauthorized process; actual publication/deployment/other consequential use matches independent acceptance and current policy. Authentication/presence, semantic approval and effect authorization are distinct; a reusable presence session is not approval for a new target.
- **Q3/Q4:** effect-controlling admission service verifies immutable subject, expected source/builder/process, target/resource/recipient, action, grant and freshness. Direct publisher/production credentials, mutable dereferencing after checks, self-edited trust roots, or nonempty approval variables defeat the boundary.
- **Q5:** substitute digest, target, parameter, tool/policy version, build source or signer; replay expired/revoked approval, race mutation and use, and attempt a valid credential through a direct path and reuse a presence session for another artifact/recipient/delegate; compare requested operation, authorized operation and independently observed actual receipt.
- **Q6:** L1 independent effect authorization and exact applicable binding; L2 automated cross-stage verification; L3 independently governed observation/roots and tested race/failure resistance. Missing mandatory admission evidence denies the new effect at every level.
- **Q7/Q8:** A3 and A1/A2 with reachable consequential use; any promotion/use transition, including configuration changes, rollback, and recovery across stages.
- **Q9:** W1-C01/02/03/05/10/11/12/14, canonical operation/subject identity, protected expectations, time/version rules and separate target authority.
- **Q10:** hard use/authorization gate for stated predicates. Accurate provenance of harmful source can still pass; W1-C12 addresses behavioral evidence without promising correctness.

**Basis:** [D-S04/E-S04/F-S07 — artifact verification](https://slsa.dev/spec/v1.2/verifying-artifacts), [C-S18 — Nx publication failure](https://nx.dev/blog/s1ngularity-postmortem).

### W1-C14 — Preserve minimal, attributable decision and effect evidence

**Owner:** D8a; each enforcement service owns event generation and D7 evidence acceptance. **Lineage:** [A-C06](A-existing-frameworks.md), [B-C07](B-frontier-practices.md), [C-CC09](C-incidents-failures.md), [D-C11](D-secure-sdlc-baseline.md), [E-C09](E-high-assurance.md), [F-C05](F-framework-red-team.md).

- **Q1/Q2:** executor-authored false statements become protected evidence, actions go missing or logs leak data. Distinguish requested dispatch, authorized decision and independently observed actual effect, with an observer that survives the declared compromise, explicit gaps and controlled disclosure.
- **Q3/Q4:** platform/resource-side authenticated events, external collectors, protected storage, retention/access policy and safe buffering. Workload-controlled deletion, sensors, timestamps, event selection, or unlogged alternate paths invalidate the evidence claim.
- **Q5:** correlate task/parent/actor/grant/policy/object/target/decision/receipt; substitute the executor command/result, suppress/replay outcomes and retain a signed false transcript; attempt deletion/forgery/flooding, interrupt collectors, kill workers and reconcile independent target receipts. Missing material evidence blocks dependent acceptance; test canary disclosure and required data minimization.
- **Q6:** L1 protected administrative, sensitive-access and consequential-action records with defined outage behavior; L2 cross-service correlation; L3 tested completeness for critical transitions and bounded loss. If a transition requires evidence, inability to preserve it blocks that transition; optional telemetry outage need not halt all work.
- **Q7/Q8:** A0 sensitive data/provider use, A1 changes, A2/A3 actions; all stages, teardown and recovery.
- **Q9:** W1-C01/02/06/07, trustworthy source events/time or ordering, stable IDs, event schema, retention/privacy owner, capacity/failure policy.
- **Q10:** hard retained-evidence integrity/access boundary; monitoring is detective defense in depth unless a protected gate consumes it. Log volume and model narratives do not demonstrate completeness.

**Basis:** [RI-S13 — bounded METR transcript findings](https://metr.org/blog/2026-08-26-openai-hugging-face-incident-investigation/), [RP-S12–14 — documented telemetry and limits](reconciliation/P-platform-government.md#1-what-do-the-nine-github-patterns-actually-establish), [D-S12/E-S15 — AU-5/AU-9/AU-12](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf), [E-S02 — evidence versus non-persistence](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-160v2r1.pdf).

### W1-C15 — Revoke effective authority and restore trusted operation

**Owner:** D8b; D2/D4/D5/D6 implement cessation and recovery. Assess termination and restored-state acceptance separately; C04 owns preventive aggregate budgets. **Lineage:** [A-C06](A-existing-frameworks.md), [B-C07](B-frontier-practices.md), [C-CC10](C-incidents-failures.md), [D-C12](D-secure-sdlc-baseline.md), [E-C08](E-high-assurance.md), [F-C04](F-framework-red-team.md).

- **Q1/Q2:** active tokens, descendants, queues, tainted artifacts, or restored state survive the initiating session; response bounds future effects, preserves evidence, and restores only admitted state under separate authority.
- **Q3/Q4:** issuer/resource revocation, queue/scheduler cancellation, runtime/network containment, registry quarantine and independently controlled recovery. Replacement grants, cached sessions, hidden jobs, self-approved break-glass, or poisoned restore images defeat the claimed bound.
- **Q5:** controlled compromised-task/token drill; attempt real service access after revocation, run queued/retried children, test partition behavior, quarantine artifacts, preserve evidence, restore a clean platform and verify policy/identity/state before re-enabling authority.
- **Q6:** L1 effective revocation including enabled descendants/retained state, exercised delivery recovery, vulnerability intake and remediation; L2 stronger coordination and evidence under distributed failures; L3 measured cessation/recovery bounds, fault tests, and stronger independent emergency custody. Bounds are profile-specific, not invented universal times.
- **Q7/Q8:** organizational A0–A3 exposure; direct A2/A3 authority and persistent A1 state; readiness in every stage, response/restore/retirement chiefly during Maintain and platform operation.
- **Q9:** W1-C01/02/04/09/10/14, response owner, complete authority/state inventory, known-good assets outside compromise scope and defined safe operating state.
- **Q10:** effective revocation/quarantine is a hard future-action boundary; plans/drills support assurance. Completed disclosure is irreversible; compensation/rollback has separate limits and safety implications.

**Basis:** [C-S16 — wrong-token revocation](https://cline.bot/blog/post-mortem-unauthorized-cline-cli-npm), [D-S14 — NIST SP 800-61r3](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-61r3.pdf), [E-S15 — known failure states](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf).

### W1-C16 — Maintain a scoped assurance case and invalidate stale claims

**Owner:** D7; the named workflow/risk owner accepts scope and residual risk in the shared C01/16 record, and all domains supply evidence. No duplicate governance score is created. **Lineage:** [D-C01](D-secure-sdlc-baseline.md), [E-C10](E-high-assurance.md), [F-C05](F-framework-red-team.md), with A/B/C composition findings.

- **Q1/Q2:** unsupported labels, stale assessments, and individually passing controls conceal unsafe composition; each critical claim has explicit losses, scope, adversary, trusted base, material predicates, evidence, residuals and invalidating changes in the shared C01/16 record. Scope cannot silently omit harmful reachable paths or convert a narrow detector/integrity claim into system safety.
- **Q3/Q4:** independent assessment/acceptance process and protected gates requiring current evidence. Agent-drafted arguments cannot authorize their own assumptions, waived tests, or exceptions; assessor/admin common control must be declared.
- **Q5:** trace sample claims from threat through boundary, configuration, test/proof and actual effect; challenge shared failures; change a model route/tool/policy/issuer/verifier and confirm affected claims require reassessment; check all twelve F2 counterexamples and uncovered edges; distinguish false conformity, specification gaps and residual semantic harm. Require current effective-policy evidence and a material-predicate observation map. A narrower claim must disclose excluded losses and any retained harmful reach to the risk owner.
- **Q6:** L1 explicit scope and relevant working evidence; L2 dependency and drift assessment; L3 maintained claim–argument–evidence case with independent challenge and justified depth.
- **Q7/Q8:** A0–A3 according to consequence/data exposure; all stages, platform changes, emergency modes and retirement.
- **Q9:** W1-C01/14 and the applicable boundary families, configuration versioning, qualified assessor, risk owner, evidence freshness and exception rules.
- **Q10:** assurance/governance, not a new technical containment boundary. A protected gate can enforce evidence validity; a written case alone cannot constrain actions.

**Basis:** [E-S01/F-S03 — assurance engineering](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-160v1r1.pdf), [A-S06 — assessment methods](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53Ar5.pdf).

### Traceability and rejected interpretations

**RECOMMENDATION:** the following reverse map ensures no original candidate disappears through consolidation. Numbers refer to W1-C families; multiple destinations separate distinct properties rather than duplicate their implementation.

| Original proposals | Synthesis destinations |
|---|---|
| A-C01; A-C02; A-C03; A-C04; A-C05; A-C06 | 01/05; 03/04; 08/09; 10; 05/13; 04/14/15 |
| B-C01; B-C02; B-C03; B-C04; B-C05; B-C06; B-C07 | 01; 03/04; 02/03; 05/12/13; 07; 06; 04/14/15 |
| C-CC01; C-CC02; C-CC03; C-CC04; C-CC05 | 01; 08/09; 03/08; 02/03/04/06; 07 |
| C-CC06; C-CC07; C-CC08; C-CC09; C-CC10 | 06/10; 09; 11/13; 14; 04/15 |
| D-C01; D-C02; D-C03; D-C04; D-C05; D-C06 | 01/16; 02/06; 05; 02; 10; 08/09 |
| D-C07; D-C08; D-C09; D-C10; D-C11; D-C12 | 02/03; 11/13; 12; 13; 14; 15 |
| E-C01; E-C02; E-C03; E-C04; E-C05 | 01/03/08; 02/03/04; 07; 09; 10/11 |
| E-C06; E-C07; E-C08; E-C09; E-C10 | 11/13; 05/12; 04/08/15; 14; 01/16 |
| F-C01; F-C02; F-C03; F-C04; F-C05 | 03/06/07/09; 05/09/10/13; 01/05; 04/15; 12/14/16 |

### Reconciliation invariants and F2 coverage

**RECOMMENDATION:** retain the seven invariants as a compact assessment view, not a second catalog. Split distinct assessment obligations inside the existing families rather than add IDs. The full original fifty-candidate reverse map above remains unchanged.

| Reconciliation invariant | Inventory and adjudicated refinement |
|---|---|
| I1 — protected authority/policy | C01/03/05/16; current effective policy and authentic inputs, protected dependencies and no self-granted expansion. |
| I2 — authorized operations/releases | C02/03/06/07/13; task/resource/recipient binding across bounded routes; labels and free-text purpose cannot authenticate themselves. |
| I3 — execution/state separation | C08 covers live consumers and justified receiving privilege; C09 covers imported/persistent state. **Remove admission as an unconditional alternative to containment.** |
| I4 — use matches approved state | C05/10/11/13; common binding vocabulary, distinct source/component/build/effect predicates; protect requested→resolved→materialized→loaded identity. |
| I5 — independent acceptance | C05/12/13/16; independence for **each material predicate** and its observation chain, not one existential independent check. |
| I6 — bounded effects/termination | C04 covers grant admission and service/sponsor/time-window budgets across separate roots; C15 covers cessation and trusted recovery. State overshoot and surviving effects separately. |
| I7 — protected effect evidence | C14/16, consumed by C12/13; independent requested/authorized/actual observations and explicit gaps; authentic storage cannot repair a false witness. |

The twelve [F2 cases](F2-post-reconciliation-red-team.md#2-twelve-counterexamples) map below. **F** means false conformity, **G** a specification/applicability gap, and **R** residual harm outside a narrower claim. Their fixtures have not been executed. The synthesis accepts a correction only where the reasoning identifies a violated property or an unsafe interpretation; it does not label every plausible attack a bypass of a fully satisfied framework.

| Case | Classification and decision | Families / required closure |
|---|---|---|
| F2-X01 configured but inactive policy | F; G in applicability precedence. Require effective session/client/policy state. | C01/06/08/16; Q3/Q4, T1 |
| F2-X02 nested consent argument | F. Preserve trusted policy through wrappers and environment changes. | C01/03/08/10; Q2/Q3, T3 |
| F2-X03 background Git consumer | F. Include preserved-config delivery and background/later consumers. | C08/09; Q3, T2 |
| F2-X04 admitted scanner sample | G in C08/I3; F once full authority claim is asserted. Separately justify receiving privilege; analysis admission is not management authority. | C02/08/10/12; Q3/Q4, T2 |
| F2-X05 evaluator target/helper egress | F. Worker-only preflight cannot cover reachable services. | C03/07/08/16; Q3, T2 |
| F2-X06 shared metadata | F. Include names/attributes and explicit collaboration grants, not just message contents. | C06/09/14/15; Q3/Q6, T2/T4 |
| F2-X07 resolved/loaded substitution | F. Observe and preserve the full identity chain through loading/use. | C10/11/13; Q2/Q3, T3 |
| F2-X08 uninspected DLP transfer | F for no-release claim; R for a truthful narrow detector claim. Restrict unsupported data/routes or explicitly withhold broader assurance. | C03/06/07/16; Q3/Q6, T4 |
| F2-X09 reused presence/deputy | F. Separate authentication freshness, approval and resolved-effect authority. | C02/03/04/13; Q1/Q2, T3 |
| F2-X10 signed false execution witness | F in evidence; G in existential independence wording. Evaluate each material predicate with a surviving observation chain. | C12/14/16; Q2/Q6, T4 |
| F2-X11 bounded independent roots exhaust service | G. Add loss-relevant shared accounting across genuine new grants; distinct from already-prohibited budget resets. | C04/15/16; Q1/Q4, T5 |
| F2-X12 correct provenance/review misses harm | R. Separate semantic evidence and residual risk from origin/authorization; do not infer universal secure output. | C11/12/16; Q2/Q4/Q5, T6 |

| Candidate interpretation | Disposition and reason |
|---|---|
| The model follows instructions, respects labels, refuses attacks, or accurately declares its task | **REJECT as a hard control.** Q3/Q4/Q5 fail when the model is the only enforcement/evidence source. Useful behavior evaluation remains defense in depth. |
| A substring hook, command-name allowlist, approval environment variable, tool annotation, or configurable “safe” mode establishes complete authority control | **REJECT as sufficient.** Real effects and alternative routes are unbound. Retain only as an implementation component under W1-C01/03/13 with tests. |
| Another agent, model vendor, reviewer account, signature, SBOM, or log stream automatically establishes assurance | **REJECT as sufficient.** Authority, shared failure, subject binding, provenance, consumer policy, and evidence coverage must be shown. |
| General label propagation across arbitrary model transformations guarantees confidential-data control | **FLAG, not promoted.** W1-C06 is research-ready only for specified external enforcement/segregation. B-C06's experimental mechanism requires Q6 validation before a hard-boundary claim. |
| Complete automatic reachability analysis of arbitrary programs, instantaneous global cancellation, or universal semantic safety | **REJECT as presently unsupported.** Use bounded interfaces, explicit unknown edges, measured residual authority, and claim-specific verification. |
| Always halt every component on any logging/isolation outage | **REJECT as universal wording.** Preserve required limits at the guarded transition; define continued essential operation and safe recovery. No permissive fallback to newly unrestricted authority. |
| L3 always requires reproducibility, physical separation, formal proof, or a fixed reviewer count | **FLAG for consequence-specific profiles.** These can strengthen named claims, but the retrieved evidence does not justify universal allocation. |

**RECOMMENDATION — future schema only:** add explicit primary/supporting owners, security property, adversary/trusted-base scope, prerequisites, bypass assumptions, transition/failure/recovery behavior, evidence producer/consumer, freshness/invalidating changes, exceptions, and boundary classification. Resolve assurance/capability applicability as one predicate. The example schema's optional L1 isolation must not permit failure of isolation on which a claimed boundary relies. No schema or catalog file is changed by this synthesis.

## 6. Resolve policy disagreements without rewriting the research record

| Disagreement or uncertainty | Evidence and competing positions | Proposed disposition |
|---|---|---|
| **Authenticated release provenance at L1 or L2** | D-C08 puts authenticated platform provenance and consumption checks at L1; E-C06 puts authentication/admission at L2. SLSA distinguishes the mechanisms but does not choose SASDLC levels. | **RECOMMENDATION:** prefer D for production-release scope. A minimum release claim needs trustworthy linkage among accepted source, actual output and build/transfer identity; unauthenticated producer assertions cannot provide it. L2/L3 strengthen tamper resistance, input closure, independence, and evidence. Q4 must test interpreted/configuration/binary cases and minimum fields. Do not claim universal SLSA conformance or require a nonexistent build step for an artifact that is transferred directly. |
| **Fail-closed only at stronger levels** | B/F explicitly require it for relied-on L1 boundaries; A agrees in its implications. E-C08 allocates explicit fail-closed authorization/isolation at L2 although E's executive discussion prohibits widening on failure. C/E sometimes associate fail-closed mechanisms with L3. | **RECOMMENDATION:** any relied-on authorization/isolation/admission boundary preserves its limit at L1. Higher levels change supported attacks, coverage, reliability and evidence. This is a prerequisite of claiming the boundary, not an advanced add-on. Stop the affected new authority; do not infer universal shutdown of running services. |
| **Human review for every consequential change versus bounded automation** | D-C03 assumes independent qualified review. B reports risk-tiered first-party automation; F supports independently administered bounded policy. SLSA Source L4 explicitly allows organization-authorized Trusted Robot exceptions. | **RECOMMENDATION:** independent acceptance is mandatory; qualified human review is the default for material consequential changes. A routine class may use independently approved deterministic constraints, protected evidence and a veto-capable gate if equivalent scope/binding is demonstrated. This remains a Q2 proposal, not a blanket exception or proof from a vendor account. A context-dependent agent does not inherit Trusted Robot status merely by being automation. [A-S16/D-S05](https://slsa.dev/spec/v1.2/source-requirements) |
| **Governance as domain, layer or shared record** | A/D require accountable ownership; original B/E/F and reconciliation favor a layer; F2 challenges duplicate records/scoring. No source dictates structure. | **RECOMMENDATION:** keep all governance decisions in one C01/16 assessment record with a named workflow owner and independent policy/risk acceptance. Remove mandatory separate G structure. The decision reduces duplication without weakening custody, scope, exceptions or evidence. Q5 tests completeness. |
| **D2 and D8 conceptual or peer-domain splits** | B/F emphasize distinct concepts; E keeps both domains provisionally; A prefers responsibility splits. | **RECOMMENDATION:** separate subowners, evidence, and tests now; retain one peer domain each. D2 must join identity to action authority; D8 must distinguish records from termination. Q5 may justify a later peer split based on missed scenarios or handoff ambiguity. |
| **D3 retained or distributed away** | Earlier synthesis/reconciliation retained a coordinator domain; F2 separates coordination records from actual decisions. Incidents establish required coverage, not a domain count. | **RECOMMENDATION:** provisionally remove peer D3, preserve original IDs and distribute every responsibility under §4. C01 names the workflow owner, D4 maintains runtime topology/lineage/accounting, and an optional profile renders it. Q5 compares both alternatives and can reverse this choice if a unique critical decision remains unowned. |
| **Independent agent review** | Government guidance recommends secondary agents/consensus; E/F require authority/input/common-failure analysis. NASA supports independence dimensions but supplies no coding-agent benchmark or diversity threshold. | **RECOMMENDATION:** retain agent critique as supporting verification. Credit independent authority/evidence only when proven separately. Leave quantitative semantic benefit non-gating unless used to justify unattended high-consequence acceptance. |
| **Provenance and reproduction versus malicious producer behavior** | All reports distinguish integrity from semantics; E's stronger build options can reduce particular builder threats. | **RECOMMENDATION:** state four separate claims: inputs identified, inputs constrained, outputs reproducible, independently reproduced. Each needs evidence; none proves safe source. Apply advanced options against named threats, not as universal L3 decorations. |
| **Centralized policy versus common failure/availability** | B/C often recommend central enforcement; F notes common administrative dependencies; E emphasizes continuity and recovery. | **RECOMMENDATION:** require consistent, protected enforcement and assess the actual topology. A central service can aid administration but is neither mandatory architecture nor automatic L2 evidence. Distributed enforcement needs equivalent coverage and version/failure semantics. |

**FACT — source discrepancies remain bounded:** the [claim review](REVIEW.md) sampled 14 risk-selected claim groups and supports their central mechanisms. It verified F's independently corrected RFC metadata, qualified Nx package-specific exposure timing, and refined Cline's no-exfiltration citation. It did not validate every original record or any implementation. The later I/L/P verification adds 54 records (169 combined), with supplier/reused-source dependence retained. This synthesis does not use a universal Nx exposure window or turn the vendor's Cline forensic conclusion into independent measurement. Check Point/vendor dates for one hooks advisory remain separately recorded; historical DNS demonstration and current AWS wording remain distinct. The Trusted Robot exception above is retained rather than silently replacing source requirements with a stronger framework preference.

### H01–H14: retain the evidence review, incorporate F2 precision

**INFERENCE:** the [full hypothesis review](EVIDENCE-RECONCILIATION.md#review-of-hypotheses-h01-h14) remains the evidence/support/limitations record: **5 CONFIRMED, 8 REFINED, H14 PARTIALLY SUPPORTED**. These are bounded design judgments, not safety guarantees or agent votes. F2's rejection of H13's literal equivalence is adopted within **REFINED**, because the valid reassessment principle remains; it is not a contradictory wholesale rejection. H14's anti-checklist principle is strongly supported while universal L3 allocation and sufficiency remain uncalibrated.

| Hypothesis | Final research verdict and resulting rule | Main evidence / F2 effect |
|---|---|---|
| H01 Foundations | **REFINED:** working conventional dependencies for the assessed scope; constrain capability when they fail. | SSDF/D baseline; scanner privilege is a conventional dependency, not an AI exception. |
| H02 Intent/authorization | **CONFIRMED:** independently authorize resolved effects using protected, authentic inputs. | ASD ISM-2157 and Strands; X02 tests nested routes. |
| H03 Compromise | **REFINED:** name the compromised unit and trusted base. | Evaluation incidents/METR; executor compromise requires different witnesses from hostile model output. |
| H04 Least capability | **REFINED:** effective data/action/state/time reach beneath A0–A3, not ordinal risk. | Git/CI/shared-state cases; retain independent-new-authorization stop criteria. |
| H05 Toolchain | **CONFIRMED:** cover all reachable consumers/services in the stated architecture. | GitSpawn/evaluation/scanner cases; arbitrary-program proofs are not promised. |
| H06 Verify at use | **CONFIRMED:** preserve binding of actual loaded state and effect through use. | Plugin4Shell/SLSA; no semantic-safety inference. |
| H07 Destination | **CONFIRMED:** actual resource/recipient and operation when policy depends on them. | Invariant/Mandiant; uninspectable releases remain visible. |
| H08 Credential/authority | **REFINED:** custody, authentication, presence, task and target authorization are distinct. | IR 8587/presence/RFC 8693; no universal fresh-human-click requirement. |
| H09 Admission | **CONFIRMED:** admit identified component states and revalidate material changes. | Skills/Tenable/Plugin4Shell; reject admission as permission for scanner management authority. |
| H10 Independence | **REFINED:** independent criteria/evidence/authority for each material predicate. | NIST/NASA and X10; genuine independent checks remain fallible on semantics (X12). |
| H11 Telemetry | **REFINED:** independently observed effects and known gaps, with minimized data. | METR/OTel/ASD; protected transcript storage is insufficient by itself. |
| H12 Classification | **REFINED:** trusted labels and consequences constrain effective capability and recipients. | NCSC/Academy/DLP; classifier coverage/failure is not complete information-flow enforcement. |
| H13 Capability change | **REFINED:** reassess material changes to reach, enforcement or assumptions before use. | Reject literal “every capability = new boundary”; GitHub future dates/defaults require actual-state checks. |
| H14 Assurance | **PARTIALLY SUPPORTED:** stronger resistance, narrower reach **or stronger justified confidence** for a named claim. | NIST assurance supports the principle; universal level thresholds/no-harm sufficiency remain unsupported. |

**FACT / source corrections:** retain Anthropic's revised July/September interpretation, the Academy/blog distinction and managed-hook clarification, GitHub's unresolved presence/telemetry documentation differences and prospective dates, Microsoft's documented DLP exclusions/fail-open behavior, and the NIST/GSA workshop-versus-standard distinction. Plugin4Shell vendor patch corroboration, Tenable rollout and Google quantitative generalization remain unresolved. LKDV pinning/package-age reproducibility guarantees and universal prevention-impossibility claims are rejected. These are detailed in [reconciliation contradictions](EVIDENCE-RECONCILIATION.md#contradictions) and [unverified/rejected claims](EVIDENCE-RECONCILIATION.md#unverified--rejected-prior-claims); neither prior lineage nor F2 creates independent empirical validation.

## 7. Reuse established concepts and map their limits

**RECOMMENDATION:** use the expanded [related-work comparison](../../../mappings/related-work.md) and [source register](../../sources.md) for detailed mappings. The following decisions identify what the framework should reference rather than recreate.

| Reuse | Source anchors and limit | Agentic addition to justify |
|---|---|---|
| Conventional development practices and assessment methods | [A-S01/D-S01 — SSDF 1.1](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-218.pdf); [A-S03 — 218A](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-218A.pdf); [A-S06 — 800-53A](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53Ar5.pdf). SSDF 1.2 remains a draft at cutoff; 218A primarily covers AI model/system production. | Trace active-agent authority and evidence across the existing process. Do not relabel every inherited control as new. |
| Governance, least privilege, separation and change control | [F-S02 — CSF 2.0](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.29.pdf); [A-S05/D-S12 — 800-53 Rev. 5](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf); [A-S07 — Secure by Design](https://www.cyber.gov.au/business-government/secure-design/secure-by-design/shifting-the-balance-of-cybersecurity-risk). The inspected 800-53 PDF is not the complete 5.2.0 catalog. | Grant ownership, protected control updates, explicit shared provider/operator responsibility, and evidence for exceptions. |
| AI-native workflow handoffs | [RL-S05 — canonical fourteen-lesson Academy course](https://academy.claude.com/courses/ai-native-sdlc-playbook/introduction) and distinct [RL-S06/B-S01 blog](https://claude.com/blog/the-ai-native-sdlc-playbook). Both have substantive security/governance; the course clarifies managed-hook installation, the blog has dedicated recurring-scan content. | Reuse handoffs and existing systems of record. Assess effect binding, trusted implementation and alternate routes; no exclusive workflow/security division or mandatory filenames. |
| Threat vocabulary and application verification | [A-S11 — OWASP Agentic Top 10](https://genai.owasp.org/download/52117/); [A-S10 — LLM 2026](https://genai.owasp.org/download/56857/?tmstv=1785822482); [A-S08 — SAMM](https://owaspsamm.org/model/); [A-S09 — ASVS](https://github.com/OWASP/ASVS). Threat lists, program maturity, and application requirements are different objects. | Map numbered/versioned risks to real development-system boundaries and tests. ACS interoperability remains exploratory; its README is not a conformance assessment. |
| Source/build provenance and supply-chain integrity | [A-S15/D-S03 — SLSA Build](https://slsa.dev/spec/v1.2/build-requirements); [A-S16/D-S05 — Source](https://slsa.dev/spec/v1.2/source-requirements); [A-S18 — OSPS v2026.08.28](https://baseline.openssf.org/versions/2026-08-28); [A-S17 — CNCF practices](https://contribute.cncf.io/projects/best-practices/security/supply-chain/supply-chain-best-practices/). Preserve track/version and Trusted Robot exceptions; no level equivalence. | Include instructions/configuration, runtime material binding, task grants, and non-build effects without claiming those are already covered by every source. |
| Government AI development and agent guidance | [A-S19 — joint development guidelines](https://www.cyber.gov.au/business-government/secure-design/artificial-intelligence/guidelines-for-secure-ai-system-development); [A-S20 — NCSC injection analysis](https://www.ncsc.gov.uk/blog-post/prompt-injection-is-not-sql-injection); [A-S22 — joint agentic guidance](https://www.cyber.gov.au/business-government/secure-design/artificial-intelligence/careful-adoption-of-agentic-ai-services); [A-S23 — ISM development guidance](https://www.cyber.gov.au/business-government/asds-cyber-security-frameworks/ism/cyber-security-guidelines/guidelines-for-software-development); [A-S21 — ENISA layering](https://www.enisa.europa.eu/sites/default/files/publications/Multilayer%20Framework%20for%20Good%20Cybersecurity%20Practices%20for%20AI.pdf). Classification/sector applicability must remain explicit. | Apply baseline → agent-specific → consequence-specific layering to the development process, and distinguish deterministic limits from model/human guardrails. |
| Workload identity, delegation and authorization | [E-S07 — 800-207A](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-207A.pdf); [E-S08 — SPIRE](https://spiffe.io/docs/latest/spire-about/spire-concepts/); [E-S10/F-S09 — RFC 8693](https://www.rfc-editor.org/rfc/rfc8693.html). Protocol fields do not supply automatic attenuation/cancellation. | Cross-service task mandate, budget, grant lineage, independently authorized expansion, and measured descendant revocation. |
| High-assurance claims, independence and resilience | [E-S01 — 800-160v1r1](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-160v1r1.pdf); [E-S02 — 800-160v2r1](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-160v2r1.pdf); [E-S13 — NASA IV&V](https://standards.nasa.gov/sites/default/files/standards/NASA/B/0/NASA-STD-87398RevB.pdf); [D-S14 — 800-61r3](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-61r3.pdf). None certifies an arbitrary agent deployment. | Scoped trusted-base/compromise arguments, composed negative tests, safe authority failure and trusted recovery. |
| LKDV lineage and added government evidence | [RL findings](reconciliation/L-prior-related.md), [RP government status](reconciliation/P-platform-government.md#3-what-is-official-guidance-what-is-a-proposal-and-how-should-the-hypotheses-change). LKDV is continuity; final IR 8587 differs from the GSA presentation/preprint and NCCoE consultation. | Reuse established vocabulary and exact source status; no author self-validation, standards-level equivalence or adoption inferred from hosting. |
| Platform enforcement patterns | [B §2](B-frontier-practices.md#2-existing-concepts-and-frameworks-to-reuse) and [RP findings](reconciliation/P-platform-government.md) compare documented Anthropic, OpenAI, Google, Microsoft/GitHub and AWS mechanisms with client/default/activation/coverage limits. | Extract OS isolation, external policy, scoped brokers, resource admission, and protected evidence as implementation patterns; test deployed versions and excluded routes instead of making product-feature requirements. |

**OPEN QUESTION — publication evidence:** rolling pages and repositories were not archived/content-hashed; source dates and selected locators preserve traceability but not immutable history. Inaccessible NSA developer/CI reports provide bibliographic leads only. NASA's general decision-aid study supports only its retrieved abstract; no numeric coding-agent approval claim follows. FIDES implementation, ACS implementations, the full 800-53 5.2.0 dataset, and referenced but uninspected whitepapers are not additional proof. Q7/Q8 give finite treatment of these limits.

## 8. Bootstrap-to-proposal changelog

| Bootstrap hypothesis | Proposed change | Reason and affected research output |
|---|---|---|
| Eight broad domains as the main structure | Propose seven peers with original IDs preserved, complete authority/data-flow graph and shared assessment record | Distinct decision ownership and simpler equivalent architecture; Q5 validates against the amended eight-domain alternative |
| D3 mixes models, tools, admission and governance | Remove mandatory peer; distribute all duties under §4; optional orchestration profile | C01 names workflow accountability; D2/D4/D6/D8 and D1/D5/D7 retain explicit subdecisions without duplicate enforcement |
| D2 combines identity/access implicitly | Explicit identity/custody, grants, and delegation responsibilities | Authentication is not task authorization; W1-C02/03/04 |
| D8 mixes runtime prevention, logs and response | Move prevention to enforcing domains; separately assess D8a evidence and D8b response/recovery | Records cannot terminate authority; W1-C14/15 |
| Six stages shown as a chain | Retain non-exclusive stage tags plus recurring admission/operation/retirement transitions | Setup, state handoff, policy changes and recovery cross stages |
| A0–A3 maximum effective capability | Preserve labels; add descriptor, transitive paths over time, and independent-authorization stop criteria | Avoid both hidden CI authority and treating every human-influencing suggestion as A3 |
| L1/L2/L3 combine mechanisms and confidence | Cumulative scoped claims; distinguish containment from evidence, forbid averaging | Strong components do not prove secure composition |
| L1 fail-closed isolation optional in example | Proposed applicability requires preservation of every relied-on boundary at all levels | Prevents inconsistent assurance/capability combinations; no schema edit yet |
| L3 includes stronger provenance without a calibrated baseline | Proposed L1 authenticated release linkage; L2/L3 stronger protection/closure/independence | Resolves D/E provisionally; Q4 calibrates artifact classes |
| Threat skeleton lists attacks/assets/boundaries | Add attacker powers, trusted base, losses, budgets, time, failure and recovery | Makes “assume compromise” and “contained” assessable |
| Evidence implicit in control design | Explicit producer/consumer, subject, policy/version, gaps, freshness and privacy | Separates claims from observations and tests actual effects |
| C08/I3 permits admission as alternative to containment | Require separately justified receiving privilege and constrained execution; keep scanner samples hostile to management assets | F2-X04; admission identity is not authority |
| C12/I5 allows existential independence reading | Require independent evidence/criteria for each material acceptance predicate | F2-X10/12; a low-value check cannot redeem a false witness or prove semantics |
| C04/I6 bounds only task/descendants | Add service/sponsor/time-window accounting across genuine separate roots; separate budget admission from cessation | F2-X11; no expansion of the sixteen-family catalog |
| Eight foundational principles | Keep all unchanged; propose composition/failure/recovery as a control-design rule | No evidence requires changing constitutional commitments |

**FACT about repository status for this assignment:** this synthesis and its open-question plan are research outputs. They do not modify the constitution, framework axes/domains, example schema, approved catalog, or original reports. Proposed names and IDs above do not take effect merely by appearing here.

## 9. Wave 1.5 is required; Wave 2 assignments are conditional

**RECOMMENDATION:** stop at this synthesis and [OPEN-QUESTIONS.md](OPEN-QUESTIONS.md). Five bounded decision work packages must close before freezing domain drafts: effective authority/termination; approval binding/independence; actual enforcement coverage; L1/L3 calibration; and taxonomy ownership. Baseline trustworthy-effect and confidentiality evidence from Q6 is required input to those gates; only advanced propagation/quantitative-review claims are conditional. Q7 gates exact source-dependent mappings. Closing a question can mean a defensible restriction or rejected claim; it does not require proving every desirable architecture secure.

After those gates are resolved and accepted, the following are **conditional Wave 2 assignments**, not work started or authorized by this report:

| Future assignment | Conditional drafting responsibility | Inputs and acceptance condition |
|---|---|---|
| C01/16 shared assessment model | Named workflow accountability and independent policy/risk ownership; scope, prerequisites, evidence and exceptions | Q1–Q5 decisions; every control has one owner and a falsifiable claim; no numeric standards equivalence |
| D1 Code & Data | Context/data classification, observation, retention, information-flow/declassification policy | Q1/Q3; Q6 only for stronger label/telemetry claims; W1-C06 and D1 interfaces |
| D2 Identity, Authorization & Delegation | Identity/custody versus task authorization; secrets/key and delegation profiles | Q1/Q2/Q4; W1-C02/03; explicit resource/recipient and effective-revocation contracts |
| Optional orchestration profile, coordinated by C01 workflow owner | Render topology, manifests, child/queue lineage and budget/evidence handoffs; each decision stays with §4 owners | Q1/Q3/Q5; no peer D3 or extra score; required capability obligations remain even without this profile |
| D4 Execution Environment | Dispatch/lineage/accounting implementation, constrained consumers, shared-state separation and safe failures | Q1/Q3/Q4; W1-C04/08/09; explicit scanner privilege and service-wide budget contracts |
| D5 Network & Communications | All-route transport and service/recipient restrictions | Q3/Q6; W1-C07; explicit allowed disclosures and residual channels |
| D6 Software & Agentic Supply Chain | Admission/use binding, materials, build evidence, updates and revocation | Q3/Q4/Q7 applicable mappings; W1-C10/11; integrity separated from semantics |
| D7 Verification & Assurance | Independent checks, source/promotion acceptance, assurance profiles/cases | Q2/Q4/Q5; W1-C05/12/13/16; binding/independence fixtures and scoped evidence rules |
| D8 Evidence, Response & Recovery | Separate D8a evidence and D8b containment/restoration sections and owners | Q1/Q3/Q4; Q6 for evidence privacy claims; W1-C14/15; measurable termination and recovery bounds |

**Conclusion — INFERENCE:** the framework's useful contribution is the connection among inherited controls when an adaptive actor can move across them. The proposed seven-domain index, preserved IDs and complete responsibility map are ready for Q5 comparison, while the sixteen families now incorporate reconciliation and F2. The evidence supports rejecting model-dependent boundaries; it does not yet have the implementation evidence or calibrated applicability rules needed to freeze domain requirements. A finite Wave 1.5 should settle those decisions before the catalog grows.
