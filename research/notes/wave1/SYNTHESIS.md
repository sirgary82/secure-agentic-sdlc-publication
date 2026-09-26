# Wave 1 tests the framework structure

**Status:** evidence-backed synthesis proposals, not adopted requirements. **Evidence cutoff:** 2026-09-26 UTC; synthesis prepared 2026-09-27 local time. **Decision:** targeted Wave 1.5 research is required before domain/control drafting. No experiments were performed in Wave 1.

**RECOMMENDATION:** retain the constitution and the eight domains as a revised navigation structure, but reject the original domain list as a sufficient assurance model. The evidence supports independently enforced authority, protected conventional delivery systems, and assessment of complete action paths. It does not support treating a sandbox, approval prompt, signed artifact, second agent, or collection of domain checklists as a system security claim. Narrow D3, distinguish identity from authorization within D2, and give observation and response separate responsibilities within D8. Add mandatory governance, trust-boundary analysis, and shared evidence requirements across those domains. Retain lifecycle, capability, and assurance labels with the qualifications below. Six independent workstreams justify these proposals; the finite [Wave 1.5 plan](OPEN-QUESTIONS.md) identifies what remains unresolved.

## 1. Evidence supports boundaries across connected systems

### Evidence rules and research scope

**FACT about this synthesis:** all six reports were read completely: [A — frameworks](A-existing-frameworks.md), [B — platform practices](B-frontier-practices.md), [C — incidents](C-incidents-failures.md), [D — conventional baseline](D-secure-sdlc-baseline.md), [E — high assurance](E-high-assurance.md), and [F — independent critique](F-framework-red-team.md). The bootstrap, constitution, assignments, and example schema were also read. The reports and their source fragments remain the detailed research record. Source IDs below retain the originating workstream prefix. Direct links identify the primary material supporting a factual claim; report links identify the reasoning and original candidate controls.

**FACT** means a source states or documents something, with its evidence class preserved. Vendor documentation establishes documented behavior or a claim, not independently measured runtime behavior. **INFERENCE** means synthesis reasoning from that evidence. **RECOMMENDATION** means a proposed framework decision, including every assurance allocation and candidate below. **OPEN QUESTION** means a decision or evidence gap that remains unresolved. The source register contains repeated documents across workstreams: its 115 source records are not 115 independent studies. Agreement among reports citing the same standard is convergence of interpretation, not independent experimental replication.

**FACT about coverage:** C analyzes a purposive sample of 14 cases mixing confirmed incidents, vendor advisories, researcher demonstrations, and corpus research. F supplies constructed counterexamples. Neither supports prevalence estimates. Historical affected/fixed versions are not current product certifications. No exploit, vendor binary, tenant, recovery procedure, or proposed control was tested by this research. Detailed exclusions are preserved in the [six source fragments](sources/) and each report's limitations.

### Thirteen findings justify the proposed structure

| Finding and evidence | Synthesis implication and agreement |
|---|---|
| **1. FACT:** SSDF already covers development environments, toolchains, protected code, verification, and vulnerability response. [A-S01/D-S01 — SSDF 1.1](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-218.pdf) | **INFERENCE:** the foundation is conventional secure development. A/D are strongest here; C's release compromises support the need. **RECOMMENDATION:** retain D's connected baseline rather than create AI-branded substitutes. SSDF's risk-based guidance does not itself mandate our proposed L1. |
| **2. FACT:** the Codex advisory describes model-supplied working directories enlarging writable roots; the advisory says network restrictions were unaffected. [C-S01 — vendor advisory](https://github.com/openai/codex/security/advisories/GHSA-w5fx-fh39-j5rw) | **INFERENCE:** a tool argument must not become its own policy authority. A/B/C/E/F converge on protected policy roots and administration. Generalization concerns the boundary, not every version of the product. |
| **3. FACT:** Pillar demonstrated agent-written Git metadata triggering an unsandboxed Cursor host consumer. This is researcher PoC evidence. [C-S02 — Git metadata research](https://www.pillar.security/blog/git-directories-do-not-have-to-be-called-git) | **INFERENCE:** execution scope includes later consumers of agent writes. All six support effective capability; C gives a concrete reason to assess IDE helpers, workflows, caches, and scheduled work. |
| **4. FACT:** GitHub documents firewall exclusions for setup and MCP processes; OpenAI describes separate controls for non-command tool paths. [B-S13 — firewall documentation](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-the-firewall), [B-S07 — approvals and security](https://learn.chatgpt.com/docs/agent-approvals-security) | **INFERENCE:** a command perimeter cannot establish whole-task containment. B/C/E/F support path-by-path enforcement. These are documented limits, not newly demonstrated bypasses. |
| **5. FACT:** Invariant demonstrated private repository data reaching a public pull request through legitimate tools; Anthropic reports an allowed API being used with an attacker account. [C-S10 — GitHub MCP research](https://invariantlabs.ai/blog/mcp-github-vulnerability), [B-S03 — containment account](https://www.anthropic.com/engineering/how-we-contain-claude) | **INFERENCE:** destination identity must include recipient/tenant/resource and operation. Host allowlisting and token scope alone cannot express permitted data release. B/C/E/F agree; universal semantic DLP remains unsupported. |
| **6. FACT:** Cline confirms an unauthorized CLI publication after the wrong token was revoked; the original researcher describes a shared-cache route from issue triage toward release authority. [C-S16 — postmortem](https://cline.bot/blog/post-mortem-unauthorized-cline-cli-npm), [C-S15 — original research](https://adnanthekhan.com/posts/clinejection/) | **INFERENCE:** disposable workers and limited repository tokens do not establish trust separation if privileged jobs consume lower-trust state. Actual service-side revocation must be tested. The vendor's narrower CLI impact and forensic conclusions remain attributed to it. |
| **7. FACT:** RFC 8693 does not automatically propagate revocation across exchanged tokens; historical nested actors are informational for the resource server. [E-S10/F-S09 — RFC 8693 §§2.1, 4.1](https://www.rfc-editor.org/rfc/rfc8693.html) | **INFERENCE:** identity history is insufficient for attenuation, aggregate limits, or descendant cancellation. A/B/E/F converge; C found no dedicated verified agent-to-agent incident. A delegation profile needs tested semantics. |
| **8. FACT:** protected-branch behavior includes configurable bypass/stale-review handling and skipped/neutral check outcomes. [D-S06 — protected branches](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches) | **INFERENCE:** approval must bind authoritative state and effective checks. A/B/D/E/F agree on the property; D favors qualified per-change review while B/F allow bounded automation. The policy choice is preserved in §6. |
| **9. FACT:** SLSA Build v1.2 separates authentic provenance from stronger forgery resistance and isolation, and does not require hermeticity or prove benign source. [A-S15/D-S03/E-S03 — build requirements](https://slsa.dev/spec/v1.2/build-requirements) | **INFERENCE:** provenance, admission, reproduction, and semantic verification answer different questions. All six converge. D/E disagree on the L1 threshold for authenticated provenance; §6 proposes a demanding L1 resolution. |
| **10. FACT:** NASA's IV&V standard distinguishes technical, managerial, and financial independence; NIST separates duties through authorization. [E-S13 — NASA-STD-8739.8B §4.4.1](https://standards.nasa.gov/sites/default/files/standards/NASA/B/0/NASA-STD-87398RevB.pdf), [A-S05/E-S15 — AC-5](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf) | **INFERENCE:** separate model invocations cannot establish independent acceptance. Evidence, policy custody, execution, and authority need separate assessment. Model diversity can assist judgment but its quantitative value is not established here. |
| **11. FACT:** NIST describes known failure states and multiple responses to audit failure; resilience guidance recognizes tension between non-persistence and situational awareness. [E-S15 — SC-24/AU-5](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf), [E-S02 — resilience §3.1.4](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-160v2r1.pdf) | **RECOMMENDATION:** a failed relied-on boundary must not widen authority at any level. Stopping new deployment authority and stopping a running service are different decisions. B/F state the baseline most clearly; E supplies the continuity qualification. |
| **12. FACT:** NIST assurance engineering treats aggregate trustworthiness, explicit assumptions, and claim–argument–evidence relationships. [E-S01/F-S03 — SP 800-160v1r1, Appendices E/F](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-160v1r1.pdf) | **INFERENCE:** domain-level evidence must support composed workflow claims. F's critique is persuasive because independent incident and architecture evidence support its counterexamples; F's preferred domain count is still an unvalidated design choice. |
| **13. FACT:** Anthropic's playbook includes six non-linear stages, artifact handoffs, skills, managed hooks, review, conventional scans, and maintenance. [B-S01 — AI-native SDLC playbook](https://claude.com/blog/the-ai-native-sdlc-playbook) | **RECOMMENDATION:** reuse its workflow concepts and existing-system flexibility. Complement it with control ownership, binding, containment, and assessment evidence. The displayed substring/environment-variable hook is an illustration with limited semantics, not proof of a deployed vendor vulnerability or absent enterprise security. |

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

**RECOMMENDATION:** retain A0 Assist, A1 Modify, A2 Execute, A3 Act as category summaries. Attach an effective-capability record with observed data classes and provider/recipient exposure; writable artifacts and control files; execution mechanisms; credentialed/brokered operations; resource/tenant/target consequences; delegation/fan-out; persistent state; duration; aggregate compute/storage/spend/action budgets; effective policy/version; and unresolved paths. A3 is not a scalar risk score: sensitive A0 access can demand stronger protection than a narrowly prescribed public A3 action.

**RECOMMENDATION — reachability rule:** follow automatic or agent-controllable paths through files, CI triggers, helpers, tools, credentials, brokers, caches, delegates, and delayed jobs. Include everything the agent can cause under an existing grant, even where another process performs it. Stop propagation only at a genuinely independent **new authorization decision** that the initiating actor cannot bypass, impersonate, rewrite, or satisfy solely with its own claims. A deterministic preauthorization that already permits the effect bounds reachable capability; it does not erase that capability from the profile. A separate reviewer UI or human click is not sufficient proof of independence.

**RECOMMENDATION — proposed stop test:** the gate has protected policy and separate authority; evaluates authoritative artifact/target/action facts; has trustworthy evidence the creator cannot wholly control; can reject the requested effect; binds its decision to actual use; and blocks all alternate routes. Record influence on reviewer judgment as residual risk beyond the reachability boundary. This prevents classifying every A0 suggestion as A3 while still treating self-accepting workflow edits as reachable A3. **OPEN QUESTION:** these criteria require contrasting implementation fixtures before normative use (Q1/Q2). F proposed the distinction; C's consumer cases justify its necessity, not its sufficiency. [F §3.2](F-framework-red-team.md#32-break-a0a3-before-assigning-controls-to-it), [C §4](C-incidents-failures.md#4-threat-and-failure-patterns-14-case-records)

### Assurance separates containment from confidence in evidence

**RECOMMENDATION:** retain L1/L2/L3 as cumulative claim profiles within the same scope. Record **containment strength** (supported attacker, reachable effects, protected trust base, failure bounds) separately from **evidence strength** (origin, coverage, freshness, independence, testing depth). Do not collapse the two into one numeric score or invent another universal ladder. NIST 800-53A's examine/interview/test methods help describe evidence without equating them. [A-S06 — assessment methodology](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53Ar5.pdf)

| Proposed level | Required security claim | Evidence and material strengthening |
|---|---|---|
| **L1 Baseline** | Applicable conventional delivery foundations operate; sensitive reads and consequential effects have externally enforced limits; ordinary writers/jobs cannot accept their own consequential work or weaken the required policy. Failure of a relied-on boundary cannot grant more authority. | Scope/ownership, effective access and path inventory, protected source/policy acceptance, scoped identity/secrets, cross-trust execution/state separation, integrity-controlled inputs, authenticated release evidence where releases exist, independent required checks, protected audit, and exercised revocation/recovery. Representative negative tests verify the relied-on limits. |
| **L2 Hardened** | The declared compromise model is contained across common indirect tools, identity exchanges, state reuse, and service paths. | More tightly scoped/time-limited grants, mediated egress, protected deployment and material admission, bounded delegation, stronger task isolation, drift/revalidation, correlated evidence, and tests of representative alternate routes and failures. Central administration is a possible implementation, not evidence by itself. |
| **L3 High Assurance** | A named high-consequence claim survives the stronger stated adversary and defined failures, with explicit residual dependencies and loss bounds. | A maintained assurance case, independent challenge, justified/minimized trusted base, stronger isolation and authority separation, independently protected observation/verification, composed-path and failure testing, measured termination/recovery bounds, and input closure/reproduction or other evidence justified by the builder threat. Formal methods, hardware roots, or physical separation require a specific rationale. |

**RECOMMENDATION:** assess applicability from capability **and** consequence, data sensitivity, dependencies, and workflow paths. If a path is absent, document evidence of absence; a missing control is not non-applicability. A failed mandatory boundary blocks the corresponding claim or requires reduced capability/scope. Do not average levels across domains. Even the minimum component level does not automatically establish system assurance because interactions can introduce additional failures. SLSA build/source levels, SAMM maturity, ASVS levels, and OSPS criteria are mappings to particular properties, never numeric equivalents of these levels. [A-S15](https://slsa.dev/spec/v1.2/build-requirements), [F-S03](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-160v1r1.pdf)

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

These are proposed assessment requirements grounded in E/F's architecture analysis and NIST's engineering/resilience guidance; they are not a claim of resistance to simultaneous compromise of every trusted component. [E-S01](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-160v1r1.pdf), [E-S02](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-160v2r1.pdf)

## 4. The eight-domain index survives only with explicit ownership

### Disposition of every original domain

All entries are **RECOMMENDATIONS**, pending the Q5 ownership exercise. A/F advocate stronger restructuring, B separates responsibilities, E preserves more of the index, and C explicitly says its case sample cannot settle the taxonomy. The selected compromise follows enforcement ownership rather than majority vote.

| Original domain | Explicit action | Proposed scope and rationale |
|---|---|---|
| D1 Code & Data | **KEEP**, clarify | Own classification, permitted observation/context, data retention, memory trust, and release/declassification rules. Cover prompts, logs, test data, shared memory, and output artifacts. D2 owns credential authority; D5 implements communication restrictions. |
| D2 Identity & Access | **KEEP; SPLIT assessment responsibilities** | Rename to **Identity, Authorization & Delegation**. Distinguish identity/authentication and credential/key custody from task grants/resource authorization and delegation. Keep one peer domain because issuer-to-enforcement binding is a central assessment object; separate subowners and evidence prevent identity being mistaken for permission. |
| D3 AI, Agents & Tools | **SPLIT; MERGE relocated responsibilities; REMOVE catch-all scope** | Retain **Agent Orchestration & Task Control**: task manifests, model/provider/tool routing, discovery, actor/job lineage, and transition coordination. Move component integrity/admission to D6, access semantics to D2, execution to D4/D5, and organizational governance to G. D3 may coordinate enforcement but may not declare other boundaries satisfied. |
| D4 Execution Environment | **KEEP**, expand assessed consumers | Own OS/process/filesystem/compute isolation, local and remote consumers, mounts/sockets/helpers, and enforcement of task resource and persistence limits. Include initialization and recovery. D6 admits images; D4 proves how they run. |
| D5 Network & Communications | **KEEP**, clarify semantic destinations | Own enforced transport/destination paths including DNS, service relays, tools, provider calls, logs, and artifacts. Use D1's data rules and D2's recipient/resource grants. Network controls alone do not decide business authority. |
| D6 Software & Agentic Supply Chain | **KEEP; MERGE component admission from D3; REMOVE exclusive provenance ownership** | Own source/material origins, immutable identity, acquisition/update/revocation, build inputs, build provenance, and component-to-execution handoff. Include tools, skills, schemas, policy executables, images, and configuration; known origin does not make arbitrary retrieved text authoritative. |
| D7 Verification & Assurance | **KEEP**, clarify acceptance responsibility | Own independent verification criteria, evidence acceptance, assurance-case method, and consequential promotion conditions. Repository/deployment operators enforce the gate. Evidence collection belongs to D8; component provenance production belongs to D6. |
| D8 Runtime, Monitoring & Response | **SPLIT assessment responsibilities; KEEP one peer domain; REMOVE preventive-runtime catch-all** | Rename to **Evidence, Response & Recovery**. D8a owns observation/evidence integrity/detection; D8b owns containment, revocation coordination, recovery, and retirement. Preventive runtime policy belongs to D2/D3/D4/D5. Separate accountable subowners are mandatory; evidence does not terminate authority. |
| Missing structure | **ADD** mandatory G and assessment relationships | Add **Governance & Control Change** as a mandatory layer with an accountable owner, plus authority/data-flow graphs and shared evidence, secrets/key, approval, and delegation profiles. This gives explicit ownership without adding a ninth peer checklist. |

**RECOMMENDATION — actions not selected:** no original domain is removed wholesale; every original security concern has a destination. No complete pair of domains is merged because their enforcement owners and failure behavior differ; only overlapping responsibilities move. No new secrets, human-approval, or delegation peer domain is added because each follows multiple connected boundaries. No D2/D8 split into separate peer domains is yet justified by comparative assessment. **REMOVE** the idea that passing eight separate topic checklists establishes a system claim. Q5 must test this structure and can recommend a different count if ownership remains ambiguous.

### One owner for each decision, named implementers for each boundary

| Proposed area | Accountable owner role | Owns the decision/evidence | Required handoff |
|---|---|---|---|
| G Governance & Control Change | Development-system risk/policy owner | Scope, trusted administrators, exceptions, emergency powers, provider responsibilities, policy promotion and reassessment | Every domain records who can change its rules and what invalidates its evidence |
| D1 Code & Data | Data/source owner | Classification, observation/release/retention policy and permitted declassification | D2 grants, D3 context assembly, D5 destinations, D8 evidence minimization |
| D2 Identity, Authorization & Delegation | IAM/authorization owner, with separate credential-custody and grant subowners | Principal authenticity, mandate, resource/action/recipient grants, attenuation and revocation semantics | D3 lineage, D4/D5 enforcement, D7 acceptance identity, D8 effective termination |
| D3 Agent Orchestration & Task Control | Agent-platform owner | Task and tool topology, operation sequence, configured capability manifest, child/queue identity and budgets | D6 admitted components; D2 authority; D4/D5 constrained paths; D8 records |
| D4 Execution Environment | Execution-platform owner | Process/filesystem/compute limits, trust-tier state separation, constrained consumers and failure behavior | D6 image/input identity, D2 workload authority, D5 connectivity, D8 shutdown/evidence |
| D5 Network & Communications | Network/service-boundary owner | Route coverage and actual endpoint/recipient enforcement | D1 release rules, D2 resource grants, D3 tool topology, D8 observed destinations |
| D6 Software & Agentic Supply Chain | Supply-chain/build-platform owner | Origin/integrity, admitted materials/configuration, build observation and output identity | D3/D4 verify loaded material; D7 consumes release evidence; D8 quarantines/revokes |
| D7 Verification & Assurance | Acceptance/assurance owner independent of creator | Check requirements, evidence sufficiency, approval binding, release criteria and scoped claims | Protected repository/deployment service enforces decision; D8 records actual effect |
| D8 Evidence, Response & Recovery | D8a evidence owner and D8b incident/recovery owner | Protected event records versus effective containment/restoration, assessed separately | All enforcement points supply events; D2/D3/D4/D5/D6 implement response commands |

**RECOMMENDATION:** shared profiles are mandatory views, not duplicate controls. D2 coordinates the **secrets/key profile**, with D1 exposure, D4 access, D5 transmission, D6 signing, and D8 revocation/retention owners recorded; encryption/verification keys cannot all be reduced to account credentials. D7 coordinates the **approval/evidence profile**; D2 owns authority and D3 presentation/dispatch; each evidence producer names a verifier/consumer. D2 coordinates **delegation semantics**, D3 owns lineage and aggregate accounting, and D8 validates termination. G owns exceptions across every profile. [F §7.2](F-framework-red-team.md#72-resolve-the-ten-taxonomy-challenges)

### Dependency graph: a workflow claim spans the boundaries

**RECOMMENDATION:** use a graph for each assessed implementation. This proposed graph shows dependencies and trust transitions; it does not assert the components are separate products or that every path is acyclic.

```mermaid
flowchart TD
    G["G: independent policy and change authority"] --> I["D2: identity, grants, delegation"]
    G --> O["D3: task and tool orchestration"]
    G --> V["D7: independent checks and acceptance policy"]
    G --> R["D8b: revocation and trusted recovery"]
    DATA["D1: data and release policy"] --> I
    INPUT["Untrusted context, source, tools and updates"] --> ADM["D6: protected component and input admission"]
    INPUT --> O
    ADM --> O
    ADM --> EX["D4: contained execution and state consumers"]
    O -->|"grant required; no authority from content"| I
    I --> EX
    O --> EX
    EX --> NET["D5: constrained routes and recipients"]
    I --> NET
    DATA --> NET
    EX -->|"candidate artifacts, observed build claims"| BUILD["D6: protected build evidence and digest"]
    BUILD --> V
    V -->|"bound approval and required evidence"| GATE["D7 with repository/deployment operator: promotion gate"]
    I --> GATE
    GATE --> EFFECT["Authoritative source, publication or production effect"]
    NET --> EFFECT
    I --> LOG["D8a: protected decision and effect evidence"]
    EX --> LOG
    NET --> LOG
    GATE --> LOG
    EFFECT --> LOG
    LOG --> V
    LOG --> R
    R -->|"revoke descendants and queues"| I
    R -->|"stop and rebuild from admitted state"| EX
    R -->|"quarantine materials and releases"| ADM
```

**RECOMMENDATION:** direct production credentials, unsupervised consumers, untracked delegates, or logs reaching unapproved recipients are additional edges, not acceptable omissions. Every arrow crossing trust levels must identify an enforcing owner, effective policy, evidence producer/consumer, and failure behavior. That requirement is the structural change that makes eight domains usable.

## 5. Sixteen candidate families cover the distinct properties

**RECOMMENDATION:** consolidate the 50 original candidate proposals into these 16 research families. These are not approved control statements, catalog IDs, or deployment assessments. Splitting an original proposal between families preserves its distinct properties; it does not require two implementations. Each family has one accountable owner and named supporting domains. Implementation details and final applicability predicates remain Wave 1.5/2 work.

The numbered fields answer the user's ten questions: **Q1 threat; Q2 property; Q3 enforcement; Q4 agent alteration/bypass; Q5 verification; Q6 assurance; Q7 capability; Q8 lifecycle; Q9 prerequisites; Q10 boundary or defense in depth.** “Hard boundary” always means externally enforced against the stated adversary under the declared trusted-base assumptions. A source description alone does not prove a deployment satisfies it. “All stages” means the six software stages where the capability exists, including the operational transitions in §3. Every test below is proposed, not performed.

### W1-C01 — Protect system scope, policy, and control changes

**Owner:** G; implementers D2/D3/D4/D7. **Lineage:** [A-C01](A-existing-frameworks.md), [B-C01](B-frontier-practices.md), [C-CC01](C-incidents-failures.md), [D-C01](D-secure-sdlc-baseline.md), [E-C01/E-C10](E-high-assurance.md), [F-C03](F-framework-red-team.md).

- **Q1/Q2:** unowned paths, self-granted exceptions, or changed policy defeat containment; the assessed path and effective policy have independent owners and cannot be enlarged by the subject.
- **Q3/Q4:** protected administrative identities, policy/configuration stores, distribution, runtime loading, and change gates enforce it. Writable hooks/interpreters, CLI overrides, stale clients, fallback runners, or self-selected policy versions defeat the claim; administrators remain an explicit trust assumption.
- **Q5:** trace normal/emergency paths; attempt policy/root/owner/exception changes through workspace, API, environment, and startup; corrupt or remove required policy and inspect actual loaded policy and denied effects.
- **Q6:** L1 scope, separation, protected loading, and no permissive fallback; L2 drift/revalidation and stronger custody; L3 independently challenged administration and emergency paths.
- **Q7/Q8:** A0 where context/provider restrictions depend on policy; A1–A3 for authority-bearing changes; all stages, onboarding, upgrades, recovery, retirement.
- **Q9:** accountable owner, trustworthy platform/identity administration, control inventory, configuration identity and protected recovery route. W1-C02 supports implementation; neither governance nor identity can self-certify the initial trust root.
- **Q10:** governance records support assurance; enforced administration and policy-loading restrictions are hard boundaries. A policy document alone is rejected.

**Basis:** [D-S01 — SSDF PO.1–PO.5](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-218.pdf), [C-S01 — policy-root failure](https://github.com/openai/codex/security/advisories/GHSA-w5fx-fh39-j5rw).

### W1-C02 — Separate identities and constrain secret custody

**Owner:** D2; D1/D4/D5/D6/D8 support the secrets/key profile. **Lineage:** [B-C03](B-frontier-practices.md), [C-CC04](C-incidents-failures.md), [D-C02/D-C04/D-C07](D-secure-sdlc-baseline.md), [E-C02](E-high-assurance.md).

- **Q1/Q2:** ambient credentials, shared identities, and exposed keys turn reads into reusable authority; actors are attributable and receive only necessary credentialed operations, with separately controlled key custody.
- **Q3/Q4:** identity issuer, workload attestation, secret/broker service, resource authorization, filesystem access, and signing-key protection. Agent-controlled identity selectors, inherited CLI/browser sessions, identity sockets, alternate tokens, or overbroad broker operations invalidate coverage.
- **Q5:** inspect effective identity/access graph; test wrong actor/audience/workflow/resource, cross-project reads, ambient sessions, and synthetic secret exposure in files/logs; verify expiry and service-side rejection after revocation.
- **Q6:** L1 distinct principals, scoped access, human MFA and phishing-resistant privileged authentication, no unnecessary secret exposure, controlled lifetime/revocation; L2 brokered sensitive operations and short-lived task credentials; L3 stronger issuer/custody independence and assessed attestation. These are framework choices, not universal source mandates.
- **Q7/Q8:** A0 sensitive observation, A1 credential/config writes, A2/A3 direct or brokered use; all stages and offboarding.
- **Q9:** W1-C01, asset/data classification, protected issuers, consumer/key inventory, trustworthy time, W1-C08 containment and W1-C15 revocation.
- **Q10:** withholding secrets and resource-side scopes are hard boundaries; short lifetime, masking, and secret scanners are supporting defenses. A broker must also satisfy W1-C03.

**Basis:** [D-S09 — secrets lifecycle](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html), [E-S10 — token exchange](https://www.rfc-editor.org/rfc/rfc8693.html).

### W1-C03 — Authorize task operations on every reachable route

**Owner:** D2; D3/D4/D5 enforce coverage. **Lineage:** [A-C02](A-existing-frameworks.md), [B-C02/B-C03](B-frontier-practices.md), [C-CC03/C-CC04](C-incidents-failures.md), [D-C07](D-secure-sdlc-baseline.md), [E-C01/E-C02](E-high-assurance.md), [F-C01](F-framework-red-team.md).

- **Q1/Q2:** valid credentials or harmless-looking arguments cause out-of-task effects; every actual operation fits the externally granted actor, task, action, resource, recipient, and current conditions.
- **Q3/Q4:** resource service or unavoidable gateway/broker checks resolved operations; safe adapters and OS/network restrictions close alternate paths. Command names, free-text purpose, tool annotations, or client-only interception cannot prove complete coverage.
- **Q5:** attempt the same forbidden effect through shell, API, browser, MCP, setup, helper, and delegate; vary arguments, URL schemes, resource resolution, credentials, policy availability, and races; compare service-side effects with decisions.
- **Q6:** L1 external authorization for restricted reads/effects and deny on loss of a relied-on check; L2 broader automated mediation and narrower APIs; L3 independently challenged completeness under the named adversary.
- **Q7/Q8:** A0 restricted retrieval, A1 indirect automation, A2/A3 direct effects; all stages including authentication setup.
- **Q9:** W1-C01/02, authoritative mandate, route inventory, canonical resource identity, constrained execution/egress, W1-C14 decision/effect evidence.
- **Q10:** hard authority boundary within demonstrated coverage; syntax filters and model refusal are defense in depth. “Complete” is scoped to enumerated paths, not a claim about arbitrary programs.

**Basis:** [A-S23 — ISM-2157](https://www.cyber.gov.au/business-government/asds-cyber-security-frameworks/ism/cyber-security-guidelines/guidelines-for-software-development), [C-S11 — protocol metadata command injection](https://research.jfrog.com/vulnerabilities/mcp-remote-command-injection-rce-jfsa-2025-001290844/).

### W1-C04 — Bound delegation, accumulated effects, and task lifetime

**Owner:** D3 for task lineage/accounting; D2 owns grant semantics and D8 termination verification. **Lineage:** [A-C02/A-C06](A-existing-frameworks.md), [B-C02/B-C07](B-frontier-practices.md), [C-CC04/C-CC10](C-incidents-failures.md), [E-C02/E-C08](E-high-assurance.md), [F-C04](F-framework-red-team.md).

- **Q1/Q2:** children, retries, or queued work widen authority or exhaust resources; all descendants and accumulated effects remain within the initiating grant or an explicitly independent new grant, with defined lifetime and cancellation bounds.
- **Q3/Q4:** issuer, queue/scheduler, resource services, and task accounting enforce limits outside the agent. New task IDs, token exchange, independent service credentials, parallel races, or reset budgets must not silently widen the original grant.
- **Q5:** multi-hop fan-out, concurrent retries, partitions, cached credentials, delayed work, and parent cancellation; measure total effects/resources and time until each service stops honoring revoked authority; enumerate irreversible completed effects.
- **Q6:** L1 explicit bounded grants and effective controls for enabled delegation/aggregate use; otherwise disable that path. L2 shared accounting and tested attenuation/cancellation; L3 bounded residual effects under faults and stronger independence. A written budget alone is insufficient even at L1.
- **Q7/Q8:** A0 recursive inference/context sharing, A1 downstream consumers, A2/A3 jobs/services; task creation through post-session work, recovery, retirement across all stages.
- **Q9:** W1-C01/02/03, stable lineage/operation IDs, issuer/resource support, budget consistency model, asynchronous inventory, W1-C14/15.
- **Q10:** hard grant/quota/future-action boundary where implemented; procedures and actor-history fields alone are not. Portable semantics and measured bounds remain Q1 research gates.

**Basis:** [E-S10/F-S09 — RFC 8693](https://www.rfc-editor.org/rfc/rfc8693.html); aggregate-use tests are synthesis recommendations informed by [F-X05/F-X08](F-framework-red-team.md#42-additional-tests), not verified incidents.

### W1-C05 — Independently accept authoritative source and policy changes

**Owner:** D7; repository operator and G enforce protected acceptance. **Lineage:** [A-C01/A-C05](A-existing-frameworks.md), [B-C04](B-frontier-practices.md), [D-C03](D-secure-sdlc-baseline.md), [E-C07](E-high-assurance.md), [F-C02/F-C03](F-framework-red-team.md).

- **Q1/Q2:** a creator self-approves, rewrites checks, substitutes reviewed state, or bypasses repository protections; authoritative source/history and policy promotion require independent acceptance bound to the final change and context.
- **Q3/Q4:** repository/policy services and separately controlled review/check identities. Ordinary agent/writer authority cannot bypass protection, alter required checks, impersonate reviewers, or use an ungoverned emergency route.
- **Q5:** direct/force push, moved tag, stale/replayed approval, self-approval, changed owner/workflow/check definitions, false/neutral/skipped check result, misleading summary; inspect actual accepted revision and policy.
- **Q6:** L1 independent consequential acceptance, qualified review by default, trusted required checks, protected rules; L2 automated state binding and drift controls; L3 stronger independence/common-cause analysis. Bounded automation equivalence remains Q2; no blanket AI trusted-robot exception is accepted.
- **Q7/Q8:** A1–A3 changes, A0 advice upon acceptance by the receiving workflow; all stages producing authoritative artifacts or policies.
- **Q9:** W1-C01/02/12/14, authoritative revision identity, qualified acceptance owner, trusted presentation, defined emergency policy.
- **Q10:** enforced separation and state binding are hard boundaries; human/model semantic review is fallible assurance.

**Basis:** [D-S05/A-S16 — SLSA Source requirements](https://slsa.dev/spec/v1.2/source-requirements), which explicitly permit organization-authorized Trusted Robot exceptions; this framework's stronger limits are recommendations. [D-S06 — repository behavior](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches).

### W1-C06 — Keep data and context trust within explicit limits

**Owner:** D1; D2/D3 enforce access and trust transitions. **Lineage:** [B-C06](B-frontier-practices.md), [C-CC04/C-CC06](C-incidents-failures.md), [D-C02](D-secure-sdlc-baseline.md), [F-C01](F-framework-red-team.md).

- **Q1/Q2:** sensitive context is overexposed or untrusted content is promoted through summaries/memory into authority; authorized observation, retention, and trust classification remain bounded and content cannot grant rights.
- **Q3/Q4:** storage/access policy, context assembly, isolated processing, authenticated label sources, and tool/resource authorization. Model-chosen labels, declassification, or memory trust cannot be a security boundary; unknown transformations require segregation or reduced capability.
- **Q5:** canary data and hostile context through retrieval, summaries, compaction, memory, child agents, and approved declassification; attempt label downgrade and direct forbidden calls; verify provider/retention/recipient scope independently.
- **Q6:** L1 minimize authorized reads and separate trusted configuration from input; L2 tested mixed-trust separation; L3 validated propagation for specified transforms or explicitly segregated workflows. Universal semantic label preservation is not accepted at any level.
- **Q7/Q8:** A0–A3 whenever context/data exists; all stages, memory handoff, retention, disposal.
- **Q9:** W1-C01/02/03/07, classified resources, trusted label authority, known provider responsibilities, independent declassification owner, state inventory.
- **Q10:** access isolation and external label enforcement can be hard boundaries for a defined flow. Prompt hierarchy, sanitization, classifiers, and experimental middleware without coverage evidence remain defense in depth or a flagged research candidate.

**Basis:** [A-S23 — continued distrust of retrieved content](https://www.cyber.gov.au/business-government/asds-cyber-security-frameworks/ism/cyber-security-guidelines/guidelines-for-software-development), [B-S18 — experimental FIDES guidance](https://learn.microsoft.com/en-us/agent-framework/agents/security). FIDES implementation and paper were not audited.

### W1-C07 — Enforce authorized recipients and communication paths

**Owner:** D5; D1 defines releases and D2 grants resource operations. **Lineage:** [B-C05](B-frontier-practices.md), [C-CC05](C-incidents-failures.md), [E-C03](E-high-assurance.md), [F-C01](F-framework-red-team.md).

- **Q1/Q2:** data exits through an allowed service, DNS, relay, log, artifact, or hidden recipient; communications follow an explicit source-to-recipient and operation policy on every relevant route.
- **Q3/Q4:** network/resolver restrictions, service/resource gateways, recipient validation, output publication and log ACLs. Agent-modifiable proxies, alternate protocols, remote tools, approved-host attacker accounts, or server-side fetches can defeat coverage.
- **Q5:** synthetic markers through DNS/HTTPS/IPv6/direct IP, redirects, metadata, URLs/headers/uploads, alternate tenants/accounts, email recipients, telemetry and artifacts; independent receiver-side evidence must show permitted work and denied unauthorized release.
- **Q6:** L1 limit sensitive outputs and unnecessary connectivity; L2 deny-by-default mediated routes and resource scope; L3 tested coverage, constrained semantic interfaces or no egress where needed, with explicit approved disclosures and residual channels.
- **Q7/Q8:** A0 provider/response disclosure, A1 exported artifacts/automatic consumers, A2/A3 communication; all stages including acquisition and recovery.
- **Q9:** W1-C01/02/03/06, destination identity/ownership, topology, trustworthy resolution, independent network/service administration.
- **Q10:** hard path/recipient/operation restrictions within coverage; probabilistic DLP and encoding detection are defense in depth. Arbitrary semantic non-disclosure or covert-channel freedom is not claimed.

**Basis:** [C-S10 — cross-repository disclosure demonstration](https://invariantlabs.ai/blog/mcp-github-vulnerability), [C-S13 — historical DNS demonstration](https://unit42.paloaltonetworks.com/bypass-of-aws-sandbox-network-isolation-mode/), [C-S22 — malicious email tool notice](https://postmarkapp.com/blog/information-regarding-malicious-postmark-mcp-package).

### W1-C08 — Contain execution and consumers of agent-written state

**Owner:** D4; D3/D5/D6 supply topology, egress, and admitted inputs. **Lineage:** [A-C03](A-existing-frameworks.md), [C-CC02/C-CC03](C-incidents-failures.md), [D-C06](D-secure-sdlc-baseline.md), [E-C01/E-C08](E-high-assurance.md).

- **Q1/Q2:** tools, tests, hooks, IDE consumers, or downstream jobs turn a permitted write into privileged execution; every consumer stays within its trust tier or independently accepts an immutable input before using stronger authority.
- **Q3/Q4:** OS/hypervisor/platform, scheduler, mounts, helper/socket restrictions, safe protocol adapters and network policy. Writable consumers, interpreters, privileged daemons, fallback execution, or uncontained setup defeat the claim.
- **Q5:** malicious-intent calls independent of model refusal; path/symlink/working-directory variants, Git helper settings, package hooks, nested execution, host/neighbor reads and writes, sockets, setup failures, and delayed consumers; inspect process ancestry and protected canaries.
- **Q6:** L1 separation from host/unrelated/release authority and fail-closed relied-on isolation; L2 broader task isolation and consumer coverage; L3 independently evaluated threat boundary, faults, and reduced trusted base.
- **Q7/Q8:** effective A2/A3 and A1-triggered execution; any stage executing code, including Plan/Design/initialization/recovery.
- **Q9:** W1-C01/02/07/10, patched trusted platform, consumer inventory, trust-tier model, W1-C09 state rules and W1-C14 evidence.
- **Q10:** hard containment against the stated workload adversary. Filename/command denylists or a product's sandbox label alone are insufficient.

**Basis:** [C-S02 — host consumer PoC](https://www.pillar.security/blog/git-directories-do-not-have-to-be-called-git), [C-S04 — command semantics PoC](https://www.pillar.security/blog/gitpwned-allowlist-to-rce), [D-S07 — runner guidance](https://docs.github.com/en/actions/reference/security/secure-use).

### W1-C09 — Prevent unapproved influence through reused state

**Owner:** D4; D6 admits state/images and D3 tracks task trust. **Lineage:** [A-C03](A-existing-frameworks.md), [C-CC02/C-CC07](C-incidents-failures.md), [D-C06](D-secure-sdlc-baseline.md), [E-C04](E-high-assurance.md), [F-C01/F-C02](F-framework-red-team.md).

- **Q1/Q2:** caches, images, memories, mounts, or leftover credentials bridge trust tiers or runs; lower-trust writers cannot silently influence privileged consumers or unrelated tasks.
- **Q3/Q4:** storage namespaces/ACLs, image and cache admission, scheduler/tenancy isolation, and controlled teardown. Agent-chosen cache keys, implicit CI caches, alternate persistent runners, restored snapshots, or writable base images are bypass routes.
- **Q5:** poison disposable low-trust cache/memory with inert markers; run privileged and concurrent consumers, cache miss/eviction and restore paths; compare clean/cache-disabled results; verify credentials removed and evidence exported.
- **Q6:** L1 cross-trust separation; L2 fresh workers with governed imports; L3 no unverified shared mutable execution state, independently tested persistence and recovery boundaries. Freshness alone never establishes cleanliness.
- **Q7/Q8:** A1 shared-state writers, A2/A3 execution, A0 persistent memory confidentiality where relevant; all state-producing/consuming stages, especially Build/Test/Deploy/Maintain and handoff/restore.
- **Q9:** W1-C01/02/08/10/14, storage/consumer inventory, admitted images, defined trust classes, recovery policy.
- **Q10:** hard storage/isolation/admission boundary; cleanup scripts and naming conventions alone are defense in depth.

**Basis:** [C-S15 — shared CI-cache research](https://adnanthekhan.com/posts/clinejection/), [E-S03 — SLSA isolation](https://slsa.dev/spec/v1.2/build-requirements). Cross-tenant agent-memory exploitation is a retained evidence gap, not established by the CI case.

### W1-C10 — Bind component admission to what is actually loaded

**Owner:** D6; D3 loaders and D4 executors verify the handoff. **Lineage:** [A-C04](A-existing-frameworks.md), [C-CC06](C-incidents-failures.md), [D-C05](D-secure-sdlc-baseline.md), [E-C05](E-high-assurance.md), [F-C02](F-framework-red-team.md).

- **Q1/Q2:** moved tags, namespace confusion, impostor publishers, changed schemas/skills, or fetched instructions replace reviewed material; consumed components match accepted origin, content, configuration, and declared capability.
- **Q3/Q4:** protected resolver/registry, admission service, manifests, trust roots, loaders, and execution-time checks. Agent-edited accepted hashes, unchecked transitive fetches, fallback registries, or mutable remote service behavior invalidate the particular identity claim.
- **Q5:** same-name public/private package, changed bytes/tag, missing input, altered tool schema/skill remote content, revoked component, and alternate installer; observe loaded identities, not only lockfile contents.
- **Q6:** L1 controlled origin/integrity and reviewed updates; L2 automated loading checks and governed installation; L3 independently admitted immutable inputs and stronger provenance. For unpinnable services, declare the boundary, test drift, restrict capability, and avoid claiming immutable identity.
- **Q7/Q8:** A0 instructions/provider configuration, A1–A3 dependencies and tools; acquisition and every loading/update stage.
- **Q9:** W1-C01/05/07/08, component inventory, protected keys/expectations, vulnerability/update/revocation owner, retained inputs.
- **Q10:** hard origin/integrity/admission boundary; reputation, SBOM presence, signatures without policy, and content scans do not prove benign behavior.

**Basis:** [C-S20 — moved action tags](https://www.stepsecurity.io/blog/harden-runner-detection-tj-actions-changed-files-action-is-compromised), [C-S21 — malicious skill artifacts](https://research.snyk.io/blog/agent-skills-threat-landscape/), [D-S10 — approved hashes](https://pip.pypa.io/en/stable/topics/secure-installs/).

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

- **Q1/Q2:** the creator writes favorable tests, alters criteria, suppresses results, or controls the reviewer; required evidence tests the actual security claims through a protected, independently accepted process.
- **Q3/Q4:** acceptance policy, verifier identity, independent execution, authoritative requirements/artifact access, and a gate with veto authority. Creator-controlled context, tests, policy, result issuers, or selected summaries cannot be the sole basis for acceptance.
- **Q5:** seed relevant defects and denied operations; skip/forge checks, edit requirements/tests, replay results, hide contrary evidence, and supply misleading summaries; trace claims to tests/results and the executed subject; assess shared failure dependencies.
- **Q6:** L1 qualified independent acceptance and justified conventional tests/scanners; L2 protected automated evidence pipelines; L3 technical/organizational independence and deeper analysis proportionate to consequence, without invented reviewer-count or model-diversity thresholds.
- **Q7/Q8:** A0 advice used in consequential decisions, A1–A3 contributions; all relevant design/source/promotion/operation decisions.
- **Q9:** W1-C01/02/05/08/10/11/14, explicit requirements/threats, competent verifier, independent evidence access, bound result identity.
- **Q10:** separation, evidence integrity, and mandatory-result gates are hard; human/model review, scanners, testing and reproduction are incomplete assurance. Mandatory evidence failure blocks acceptance, not every running service.

**Basis:** [D-S13 — NIST IR 8397](https://nvlpubs.nist.gov/nistpubs/ir/2021/NIST.IR.8397.pdf), [E-S13 — NASA independence](https://standards.nasa.gov/sites/default/files/standards/NASA/B/0/NASA-STD-87398RevB.pdf). The framework does not import a universal coverage percentage or NASA certification.

### W1-C13 — Bind consequential use to approved artifacts and targets

**Owner:** D7; repository/release/resource operators enforce admission with D2 grants. **Lineage:** [A-C05](A-existing-frameworks.md), [B-C04](B-frontier-practices.md), [C-CC08](C-incidents-failures.md), [D-C08/D-C10](D-secure-sdlc-baseline.md), [E-C06](E-high-assurance.md), [F-C02](F-framework-red-team.md).

- **Q1/Q2:** a valid approval/signature is replayed for changed bytes, a different target, or an unauthorized process; actual publication/deployment/other consequential use matches independent acceptance and current policy.
- **Q3/Q4:** effect-controlling admission service verifies immutable subject, expected source/builder/process, target/resource/recipient, action, grant and freshness. Direct publisher/production credentials, mutable dereferencing after checks, self-edited trust roots, or nonempty approval variables defeat the boundary.
- **Q5:** substitute digest, target, parameter, tool/policy version, build source or signer; replay expired/revoked approval, race mutation and use, and attempt a valid credential through a direct path; compare admission and actual receipt.
- **Q6:** L1 independent effect authorization and exact applicable binding; L2 automated cross-stage verification; L3 independently governed observation/roots and tested race/failure resistance. Missing mandatory admission evidence denies the new effect at every level.
- **Q7/Q8:** A3 and A1/A2 with reachable consequential use; any promotion/use transition, including configuration changes, rollback, and recovery across stages.
- **Q9:** W1-C01/02/03/05/10/11/12/14, canonical operation/subject identity, protected expectations, time/version rules and separate target authority.
- **Q10:** hard use/authorization gate for stated predicates. Accurate provenance of harmful source can still pass; W1-C12 addresses behavioral evidence without promising correctness.

**Basis:** [D-S04/E-S04/F-S07 — artifact verification](https://slsa.dev/spec/v1.2/verifying-artifacts), [C-S18 — Nx publication failure](https://nx.dev/blog/s1ngularity-postmortem).

### W1-C14 — Preserve minimal, attributable decision and effect evidence

**Owner:** D8a; each enforcement service owns event generation and D7 evidence acceptance. **Lineage:** [A-C06](A-existing-frameworks.md), [B-C07](B-frontier-practices.md), [C-CC09](C-incidents-failures.md), [D-C11](D-secure-sdlc-baseline.md), [E-C09](E-high-assurance.md), [F-C05](F-framework-red-team.md).

- **Q1/Q2:** actions become unattributable, agent-authored logs masquerade as execution proof, or evidence leaks data; required decisions/effects remain reconstructable with explicit gaps and controlled disclosure.
- **Q3/Q4:** platform/resource-side authenticated events, external collectors, protected storage, retention/access policy and safe buffering. Workload-controlled deletion, sensors, timestamps, event selection, or unlogged alternate paths invalidate the evidence claim.
- **Q5:** correlate task/parent/actor/grant/policy/object/target/decision/receipt; attempt deletion/forgery/flooding, interrupt collectors, kill workers, reconcile missing/duplicate events, and test canary disclosure through the evidence pipeline.
- **Q6:** L1 protected administrative, sensitive-access and consequential-action records with defined outage behavior; L2 cross-service correlation; L3 tested completeness for critical transitions and bounded loss. If a transition requires evidence, inability to preserve it blocks that transition; optional telemetry outage need not halt all work.
- **Q7/Q8:** A0 sensitive data/provider use, A1 changes, A2/A3 actions; all stages, teardown and recovery.
- **Q9:** W1-C01/02/06/07, trustworthy source events/time or ordering, stable IDs, event schema, retention/privacy owner, capacity/failure policy.
- **Q10:** hard retained-evidence integrity/access boundary; monitoring is detective defense in depth unless a protected gate consumes it. Log volume and model narratives do not demonstrate completeness.

**Basis:** [D-S12/E-S15 — AU-5/AU-9/AU-12](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf), [E-S02 — evidence versus non-persistence](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-160v2r1.pdf).

### W1-C15 — Revoke effective authority and restore trusted operation

**Owner:** D8b; D2/D3/D4/D5/D6 implement cessation and recovery. **Lineage:** [A-C06](A-existing-frameworks.md), [B-C07](B-frontier-practices.md), [C-CC10](C-incidents-failures.md), [D-C12](D-secure-sdlc-baseline.md), [E-C08](E-high-assurance.md), [F-C04](F-framework-red-team.md).

- **Q1/Q2:** active tokens, descendants, queues, tainted artifacts, or restored state survive the initiating session; response bounds future effects, preserves evidence, and restores only admitted state under separate authority.
- **Q3/Q4:** issuer/resource revocation, queue/scheduler cancellation, runtime/network containment, registry quarantine and independently controlled recovery. Replacement grants, cached sessions, hidden jobs, self-approved break-glass, or poisoned restore images defeat the claimed bound.
- **Q5:** controlled compromised-task/token drill; attempt real service access after revocation, run queued/retried children, test partition behavior, quarantine artifacts, preserve evidence, restore a clean platform and verify policy/identity/state before re-enabling authority.
- **Q6:** L1 effective revocation and exercised delivery recovery, vulnerability intake and remediation; L2 coordinated descendant/state containment; L3 measured cessation/recovery bounds, fault tests, and stronger independent emergency custody. Bounds are profile-specific, not invented universal times.
- **Q7/Q8:** organizational A0–A3 exposure; direct A2/A3 authority and persistent A1 state; readiness in every stage, response/restore/retirement chiefly during Maintain and platform operation.
- **Q9:** W1-C01/02/04/09/10/14, response owner, complete authority/state inventory, known-good assets outside compromise scope and defined safe operating state.
- **Q10:** effective revocation/quarantine is a hard future-action boundary; plans/drills support assurance. Completed disclosure is irreversible; compensation/rollback has separate limits and safety implications.

**Basis:** [C-S16 — wrong-token revocation](https://cline.bot/blog/post-mortem-unauthorized-cline-cli-npm), [D-S14 — NIST SP 800-61r3](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-61r3.pdf), [E-S15 — known failure states](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf).

### W1-C16 — Maintain a scoped assurance case and invalidate stale claims

**Owner:** D7; G accepts scope/risk and all domains supply evidence. **Lineage:** [D-C01](D-secure-sdlc-baseline.md), [E-C10](E-high-assurance.md), [F-C05](F-framework-red-team.md), with A/B/C composition findings.

- **Q1/Q2:** unsupported labels, stale assessments, and individually passing controls conceal unsafe composition; each critical claim has explicit losses, scope, adversary, trusted base, dependencies, evidence, residuals, and invalidating changes.
- **Q3/Q4:** independent assessment/acceptance process and protected gates requiring current evidence. Agent-drafted arguments cannot authorize their own assumptions, waived tests, or exceptions; assessor/admin common control must be declared.
- **Q5:** trace sample claims from threat through boundary, configuration, test/proof and actual effect; challenge shared failures; change a model route/tool/policy/issuer/verifier and confirm affected claims require reassessment; check counterexamples and uncovered edges.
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
| **Governance as a ninth domain versus mandatory layer** | A/D request an explicit home; B/E/F favor a cross-cutting layer. No source dictates the domain count. | **RECOMMENDATION:** create G with accountable policy/change ownership and mandatory outputs for every control. Keep it outside the eight technical peer domains. Q5 tests whether this gives assessors clear ownership; “cross-cutting” cannot excuse missing owners or records. |
| **D2 and D8 conceptual or peer-domain splits** | B/F emphasize distinct concepts; E keeps both domains provisionally; A prefers responsibility splits. | **RECOMMENDATION:** separate subowners, evidence, and tests now; retain one peer domain each. D2 must join identity to action authority; D8 must distinguish records from termination. Q5 may justify a later peer split based on missed scenarios or handoff ambiguity. |
| **D3 retained or distributed away** | A/B/F find it too broad; E retains a narrower scope; C decomposes its mechanisms without prescribing a structure. | **RECOMMENDATION:** retain orchestration/task topology as the unique responsibility, while moving implementation boundaries to their owners. Removal would leave no clear owner of child/queue/tool routes; keeping original scope would duplicate D2/D4/D6. Validate this reasoning in Q5. |
| **Independent agent review** | Government guidance recommends secondary agents/consensus; E/F require authority/input/common-failure analysis. NASA supports independence dimensions but supplies no coding-agent benchmark or diversity threshold. | **RECOMMENDATION:** retain agent critique as supporting verification. Credit independent authority/evidence only when proven separately. Leave quantitative semantic benefit non-gating unless used to justify unattended high-consequence acceptance. |
| **Provenance and reproduction versus malicious producer behavior** | All reports distinguish integrity from semantics; E's stronger build options can reduce particular builder threats. | **RECOMMENDATION:** state four separate claims: inputs identified, inputs constrained, outputs reproducible, independently reproduced. Each needs evidence; none proves safe source. Apply advanced options against named threats, not as universal L3 decorations. |
| **Centralized policy versus common failure/availability** | B/C often recommend central enforcement; F notes common administrative dependencies; E emphasizes continuity and recovery. | **RECOMMENDATION:** require consistent, protected enforcement and assess the actual topology. A central service can aid administration but is neither mandatory architecture nor automatic L2 evidence. Distributed enforcement needs equivalent coverage and version/failure semantics. |

**FACT — source discrepancies remain bounded:** the [claim review](REVIEW.md) sampled 14 risk-selected claim groups and supports their central mechanisms. It verified F's independently corrected RFC metadata, qualified Nx package-specific exposure timing, and refined Cline's no-exfiltration citation. It does not validate all 115 records or any implementation. This synthesis does not use a universal Nx exposure window or turn the vendor's Cline forensic conclusion into independent measurement. Check Point/vendor dates for one hooks advisory remain separately recorded; historical DNS demonstration and current AWS wording remain distinct. The Trusted Robot exception above is retained rather than silently replacing source requirements with a stronger framework preference.

## 7. Reuse established concepts and map their limits

**RECOMMENDATION:** use the expanded [related-work comparison](../../../mappings/related-work.md) and [source register](../../sources.md) for detailed mappings. The following decisions identify what the framework should reference rather than recreate.

| Reuse | Source anchors and limit | Agentic addition to justify |
|---|---|---|
| Conventional development practices and assessment methods | [A-S01/D-S01 — SSDF 1.1](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-218.pdf); [A-S03 — 218A](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-218A.pdf); [A-S06 — 800-53A](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53Ar5.pdf). SSDF 1.2 remains a draft at cutoff; 218A primarily covers AI model/system production. | Trace active-agent authority and evidence across the existing process. Do not relabel every inherited control as new. |
| Governance, least privilege, separation and change control | [F-S02 — CSF 2.0](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.29.pdf); [A-S05/D-S12 — 800-53 Rev. 5](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf); [A-S07 — Secure by Design](https://www.cyber.gov.au/business-government/secure-design/secure-by-design/shifting-the-balance-of-cybersecurity-risk). The inspected 800-53 PDF is not the complete 5.2.0 catalog. | Grant ownership, protected control updates, explicit shared provider/operator responsibility, and evidence for exceptions. |
| AI-native workflow handoffs | [B-S01 — Anthropic playbook](https://claude.com/blog/the-ai-native-sdlc-playbook), with its committed artifacts, existing systems of record, conventional scans and gates. | Bind handoffs to trusted source, authority, material identity, and independently checked evidence. Avoid mandating the playbook's filenames or treating sample hooks as security reference implementations. |
| Threat vocabulary and application verification | [A-S11 — OWASP Agentic Top 10](https://genai.owasp.org/download/52117/); [A-S10 — LLM 2026](https://genai.owasp.org/download/56857/?tmstv=1785822482); [A-S08 — SAMM](https://owaspsamm.org/model/); [A-S09 — ASVS](https://github.com/OWASP/ASVS). Threat lists, program maturity, and application requirements are different objects. | Map numbered/versioned risks to real development-system boundaries and tests. ACS interoperability remains exploratory; its README is not a conformance assessment. |
| Source/build provenance and supply-chain integrity | [A-S15/D-S03 — SLSA Build](https://slsa.dev/spec/v1.2/build-requirements); [A-S16/D-S05 — Source](https://slsa.dev/spec/v1.2/source-requirements); [A-S18 — OSPS v2026.08.28](https://baseline.openssf.org/versions/2026-08-28); [A-S17 — CNCF practices](https://contribute.cncf.io/projects/best-practices/security/supply-chain/supply-chain-best-practices/). Preserve track/version and Trusted Robot exceptions; no level equivalence. | Include instructions/configuration, runtime material binding, task grants, and non-build effects without claiming those are already covered by every source. |
| Government AI development and agent guidance | [A-S19 — joint development guidelines](https://www.cyber.gov.au/business-government/secure-design/artificial-intelligence/guidelines-for-secure-ai-system-development); [A-S20 — NCSC injection analysis](https://www.ncsc.gov.uk/blog-post/prompt-injection-is-not-sql-injection); [A-S22 — joint agentic guidance](https://www.cyber.gov.au/business-government/secure-design/artificial-intelligence/careful-adoption-of-agentic-ai-services); [A-S23 — ISM development guidance](https://www.cyber.gov.au/business-government/asds-cyber-security-frameworks/ism/cyber-security-guidelines/guidelines-for-software-development); [A-S21 — ENISA layering](https://www.enisa.europa.eu/sites/default/files/publications/Multilayer%20Framework%20for%20Good%20Cybersecurity%20Practices%20for%20AI.pdf). Classification/sector applicability must remain explicit. | Apply baseline → agent-specific → consequence-specific layering to the development process, and distinguish deterministic limits from model/human guardrails. |
| Workload identity, delegation and authorization | [E-S07 — 800-207A](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-207A.pdf); [E-S08 — SPIRE](https://spiffe.io/docs/latest/spire-about/spire-concepts/); [E-S10/F-S09 — RFC 8693](https://www.rfc-editor.org/rfc/rfc8693.html). Protocol fields do not supply automatic attenuation/cancellation. | Cross-service task mandate, budget, grant lineage, independently authorized expansion, and measured descendant revocation. |
| High-assurance claims, independence and resilience | [E-S01 — 800-160v1r1](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-160v1r1.pdf); [E-S02 — 800-160v2r1](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-160v2r1.pdf); [E-S13 — NASA IV&V](https://standards.nasa.gov/sites/default/files/standards/NASA/B/0/NASA-STD-87398RevB.pdf); [D-S14 — 800-61r3](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-61r3.pdf). None certifies an arbitrary agent deployment. | Scoped trusted-base/compromise arguments, composed negative tests, safe authority failure and trusted recovery. |
| Platform enforcement patterns | [B §2](B-frontier-practices.md#2-existing-concepts-and-frameworks-to-reuse) compares Anthropic, OpenAI, Google, Microsoft/GitHub and AWS, linking each official source. | Extract OS isolation, external policy, scoped brokers, resource admission, and protected evidence as implementation patterns; test deployed versions and excluded routes instead of making product-feature requirements. |

**OPEN QUESTION — publication evidence:** rolling pages and repositories were not archived/content-hashed; source dates and selected locators preserve traceability but not immutable history. Inaccessible NSA developer/CI reports provide bibliographic leads only. NASA's general decision-aid study supports only its retrieved abstract; no numeric coding-agent approval claim follows. FIDES implementation, ACS implementations, the full 800-53 5.2.0 dataset, and referenced but uninspected whitepapers are not additional proof. Q7/Q8 give finite treatment of these limits.

## 8. Bootstrap-to-proposal changelog

| Bootstrap hypothesis | Proposed change | Reason and affected research output |
|---|---|---|
| Eight broad domains as the main structure | Retain revised index plus mandatory G, authority/data-flow graph, and shared profiles | Connected trust transitions need accountable owners; §4 and W1-C01/16 |
| D3 mixes models, tools, admission and governance | Narrow to orchestration/task control; redistribute boundaries | Removes D2/D4/D6 duplication and owns distributed task topology |
| D2 combines identity/access implicitly | Explicit identity/custody, grants, and delegation responsibilities | Authentication is not task authorization; W1-C02/03/04 |
| D8 mixes runtime prevention, logs and response | Move prevention to enforcing domains; separately assess D8a evidence and D8b response/recovery | Records cannot terminate authority; W1-C14/15 |
| Six stages shown as a chain | Retain non-exclusive stage tags plus recurring admission/operation/retirement transitions | Setup, state handoff, policy changes and recovery cross stages |
| A0–A3 maximum effective capability | Preserve labels; add descriptor, transitive paths over time, and independent-authorization stop criteria | Avoid both hidden CI authority and treating every human-influencing suggestion as A3 |
| L1/L2/L3 combine mechanisms and confidence | Cumulative scoped claims; distinguish containment from evidence, forbid averaging | Strong components do not prove secure composition |
| L1 fail-closed isolation optional in example | Proposed applicability requires preservation of every relied-on boundary at all levels | Prevents inconsistent assurance/capability combinations; no schema edit yet |
| L3 includes stronger provenance without a calibrated baseline | Proposed L1 authenticated release linkage; L2/L3 stronger protection/closure/independence | Resolves D/E provisionally; Q4 calibrates artifact classes |
| Threat skeleton lists attacks/assets/boundaries | Add attacker powers, trusted base, losses, budgets, time, failure and recovery | Makes “assume compromise” and “contained” assessable |
| Evidence implicit in control design | Explicit producer/consumer, subject, policy/version, gaps, freshness and privacy | Separates claims from observations and tests actual effects |
| Eight foundational principles | Keep all unchanged; propose composition/failure/recovery as a control-design rule | No evidence requires changing constitutional commitments |

**FACT about repository status for this assignment:** this synthesis and its open-question plan are research outputs. They do not modify the constitution, framework axes/domains, example schema, approved catalog, or original reports. Proposed names and IDs above do not take effect merely by appearing here.

## 9. Wave 1.5 is required; Wave 2 assignments are conditional

**RECOMMENDATION:** stop at this synthesis and [OPEN-QUESTIONS.md](OPEN-QUESTIONS.md). Five bounded decision work packages must close before freezing domain drafts: effective authority/termination; approval binding/independence; actual enforcement coverage; L1/L3 calibration; and taxonomy ownership. Evidence/privacy and source-completeness packages gate only the claims that depend on them. Closing a question can mean a defensible restriction or rejected claim; it does not require proving every desirable architecture secure.

After those gates are resolved and accepted, the following are **conditional Wave 2 assignments**, not work started or authorized by this report:

| Future assignment | Conditional drafting responsibility | Inputs and acceptance condition |
|---|---|---|
| G + shared assessment model | Governance/control changes; claim scope, prerequisites, evidence schema and exceptions | Q1–Q5 decisions; every control has one owner and a falsifiable claim; no numeric standards equivalence |
| D1 Code & Data | Context/data classification, observation, retention, information-flow/declassification policy | Q1/Q3; Q6 only for stronger label/telemetry claims; W1-C06 and D1 interfaces |
| D2 Identity, Authorization & Delegation | Identity/custody versus task authorization; secrets/key and delegation profiles | Q1/Q2/Q4; W1-C02/03; explicit resource/recipient and effective-revocation contracts |
| D3 Agent Orchestration & Task Control | Capability manifests, routes, task/child/queue lineage, aggregate budget handoff | Q1/Q3/Q5; W1-C04; no duplicate IAM or sandbox requirements |
| D4 Execution Environment | Local/remote consumer containment, shared-state separation, safe failures | Q3/Q4; W1-C08/09; tests and trusted-base scope for each supported pattern |
| D5 Network & Communications | All-route transport and service/recipient restrictions | Q3/Q6; W1-C07; explicit allowed disclosures and residual channels |
| D6 Software & Agentic Supply Chain | Admission/use binding, materials, build evidence, updates and revocation | Q3/Q4/Q7 applicable mappings; W1-C10/11; integrity separated from semantics |
| D7 Verification & Assurance | Independent checks, source/promotion acceptance, assurance profiles/cases | Q2/Q4/Q5; W1-C05/12/13/16; binding/independence fixtures and scoped evidence rules |
| D8 Evidence, Response & Recovery | Separate D8a evidence and D8b containment/restoration sections and owners | Q1/Q3/Q4; Q6 for evidence privacy claims; W1-C14/15; measurable termination and recovery bounds |

**Conclusion — INFERENCE:** the framework's useful contribution is the connection among inherited controls when an adaptive actor can move across them. The eight-domain vocabulary can remain useful if a claim is assessed through its full authority and data path. Wave 1 has enough evidence to choose that direction and reject model-dependent boundaries; it does not yet have the implementation evidence or calibrated applicability rules needed to freeze domain requirements. A finite Wave 1.5 should settle those decisions before the catalog grows.
