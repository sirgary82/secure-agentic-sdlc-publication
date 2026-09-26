# Wave 1 F — Framework Red Team / Taxonomy Critic

**Status:** Independent research and adversarial critique; proposals for synthesis, not approved controls or constitutional edits. **Evidence cutoff and retrieval:** 2026-09-26 UTC. All required bootstrap files and agent assignments were read in full before analysis. No other workstream output, source fragment, or conclusion was read. Source IDs refer to [F's source register](sources/F-sources.md), which records versions, locators, and retrieval limitations.

**Reading convention:** FACT means an attributable source statement or direct observation of the bootstrap. INFERENCE means this workstream's reasoning. RECOMMENDATION means a proposed framework decision. OPEN QUESTION means unresolved work. All F-X examples are constructed scenarios, not discovered incidents. Sections 3–9 are analytical proposals unless explicitly marked FACT; source citations identify their conceptual basis, not external endorsement of the proposal.

## 1. Executive findings

1. **INFERENCE — The eight-domain list survives as a navigation aid, but fails as a sufficient assurance structure.** A list of mechanisms does not show whether their policies agree at the point where an action becomes consequential. A coherent framework needs explicit system scope, authority and data-flow paths, protected transitions, and an argument that the controls compose. NIST already treats aggregate trustworthiness as a separate engineering problem. [F-S03, Appendix E.7](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-160v1r1.pdf)
2. **RECOMMENDATION — Add a mandatory governance and change-control layer.** It should own risk decisions, exceptions, policy changes, platform administration, and reassessment triggers. Merely adding a ninth checklist would leave the composition failure intact. [F-S02, Section 2](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.29.pdf)
3. **RECOMMENDATION — Narrow D3 to agent control-plane admission and orchestration.** Move component integrity to D6, process containment to D4, and authorization semantics to D2. D3 currently mixes objects, activities, vendors, and governance.
4. **RECOMMENDATION — Make provenance and evidence requirements cross-cutting.** Build provenance, input origin, authorization decisions, executed-object identity, review evidence, and incident reconstruction establish different claims. A signature alone proves none of their semantic correctness. [F-S07](https://slsa.dev/spec/v1.2/verifying-artifacts)
5. **RECOMMENDATION — Keep A0–A3 as summaries, with a capability descriptor and explicit reachability analysis beneath them.** Maximum effect is useful for finding hidden authority but unsuitable as a scalar risk score. A0 with unrestricted sensitive observation can be higher risk than a narrowly constrained A3 operation.
6. **INFERENCE — Independence is a property of authority, inputs, and failure modes, not the number of agents or accounts.** A creator-controlled reviewer is a second interface to the same authority. Model diversity may help error detection but does not itself establish a security boundary. [F-S04, AC-5](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf)
7. **RECOMMENDATION — Explicitly model delegation and cancellation across systems.** An actor chain is not necessarily an attenuated authorization chain, and stopping the initiating agent need not stop descendants. [F-S09, Sections 2.1 and 4.1](https://www.rfc-editor.org/rfc/rfc8693.html)
8. **RECOMMENDATION — Keep L1 demanding and make L3 a scoped, maintained assurance claim.** Applicable foundational boundaries cannot become optional merely because a workload is labelled L1. Higher levels should change the credible attack paths and strength of evidence, with residual dependencies stated.
9. **RECOMMENDATION — Preserve all eight constitutional principles.** Clarify their operational meaning and propose an explicit composition/recovery addition for synthesis. Nothing in this workstream justifies silently weakening them.

## 2. Existing concepts and frameworks to reuse

These are narrow factual anchors. They do not prescribe the final taxonomy.

| Status | Source-backed finding | Reusable concept and limitation |
|---|---|---|
| FACT | Saltzer and Schroeder cover complete mediation, dynamic authority, separation of privilege, shared mechanisms, and usable protection interfaces. [F-S01, I.A.2–3](https://www.mit.edu/~Saltzer/publications/protection/Basic.html) | Reuse the concepts; avoid branding least privilege or confused authority as uniquely agentic. |
| FACT | CSF 2.0 gives GOVERN an explicit role and says its functions operate concurrently. [F-S02, Section 2](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.29.pdf) | Make governance visible; do not convert its functions into a mandatory SDLC sequence. |
| FACT | NIST SP 800-160 calls for claims, arguments, evidence, and assumptions; component assertions do not establish aggregate trustworthiness. It also treats protection through failures and transitions. [F-S03, Sections 4.3, E.7–8, F.2](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-160v1r1.pdf) | Reuse assurance-case reasoning and explicit loss objectives. A checklist is supporting evidence, not the top-level argument. |
| FACT | SP 800-53 AC-5 addresses separation across systems; CM-3 covers controlled changes; AU-9 protects audit information; IR-4 includes containment and recovery. [F-S04, named controls](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf) | These are existing foundations. Their applicability and enhancements still require scoping. |
| FACT | SSDF 1.1 integrates practices with different SDLC models and includes toolchain integration, evidence, organizational responsibility, and end-of-support considerations. [F-S05, Section 1, PO.1–3](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-218.pdf) | Preserve conventional secure development; express agent-specific changes as extensions and mappings. |
| FACT | SLSA v1.2 added the Source Track; source and build tracks address different threats and have separate levels. [F-S08](https://slsa.dev/blog/2025/11/announce-slsa-v1.2), [Tracks](https://slsa.dev/spec/v1.2/tracks) | Use versioned mappings. “SLSA level” without a track is ambiguous, and its levels are not SASDLC L1–L3. |
| FACT | SLSA verification checks provenance against trusted builders and expected build parameters. Its threat model includes verifier-expectation tampering, common control of reviewer accounts, and cache poisoning; it excludes several threats including availability and malicious-producer behavior. [F-S07](https://slsa.dev/spec/v1.2/verifying-artifacts), [F-S06](https://slsa.dev/spec/v1.2/threats) | Reuse integrity claims and explicit exclusions. Do not present signed artifacts as proof of safe behavior. |
| FACT | RFC 8693 distinguishes actor delegation from impersonation. Token exchange does not automatically link later revocation; nested prior actors in `act` are informational and excluded from resource-server authorization decisions. [F-S09, Sections 1.1, 2.1, 4.1](https://www.rfc-editor.org/rfc/rfc8693.html) | Build explicit attenuation and cancellation semantics instead of inferring them from token format. |
| FACT | The versioned MCP authorization text requires audience validation and separate upstream tokens, and addresses per-client consent for the proxy case. [F-S10, Security Considerations](https://raw.githubusercontent.com/modelcontextprotocol/modelcontextprotocol/main/docs/specification/2025-06-18/basic/authorization.mdx) | Protocol conformance is one boundary; tool admission does not settle action-level authorization. Mutable-branch limitation is recorded in the register. |
| FACT | NIST zero trust separates authentication and authorization, resource-specific access, and policy enforcement. [F-S11, Sections 2.1 and 3](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-207.pdf) | Host allowlisting and authenticated identity are insufficient descriptions of allowed effects. |
| FACT | NASA's original research abstract reports improved performance with accurate decision aids alongside characteristic errors when aids fail. [F-S12, abstract](https://ntrs.nasa.gov/citations/19980048379) | Treat human oversight as fallible. The study is not a measured coding-agent approval benchmark; full report access failed. |
| FACT | SP 800-57 distinguishes key types and lifecycles, including signing and later verification. [F-S13, Sections 5, 7–8 and Appendix B.3](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-57pt1r5.pdf) | Account credentials do not cover the whole secrets/key problem. Long-lived verification evidence may outlive an execution session. |

## 3. Agentic-specific gaps and axis stress tests

### 3.1 What actually changes

**INFERENCE:** The distinctive pressure comes from adaptive selection and composition of operations over mixed-trust context. A single development task can become a distributed program spanning shell commands, repository changes, remote tools, asynchronous jobs, and another agent's credentials. Existing controls remain relevant, but the framework must connect their scopes. The original threat skeleton recognizes unsafe chaining; the domain taxonomy does not yet specify who verifies the chain. This follows from the constitutional scope and the composition problem in [F-S03](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-160v1r1.pdf).

**RECOMMENDATION:** Treat the task/session, tool invocation, delegated job, and artifact promotion as separately identifiable security objects. Record which principal can create, approve, execute, cancel, or change each object. Shared state, retries, scheduled continuations, and tool discovery must be part of this model. Calling a service an “agent,” “tool,” or “MCP server” must not change how its actual authority is assessed.

### 3.2 Break A0–A3 before assigning controls to it

| Constructed test | Problem with a single maximum label | Proposed interpretation |
|---|---|---|
| A0 reads sensitive code through a hosted inference provider. | Read access already creates a confidentiality boundary; A0 is not harmless. | Describe observation, provider exposure, retention, and output recipients independently of mutation capability. |
| A1 edits a workflow, hook, task definition, or instruction file that a privileged worker automatically consumes. | A “draft” can become executable authority through another system. | Follow the automatic consumption path to A2/A3; require evidence for any claimed intervening authorization boundary. |
| A2 runs arbitrary code in an offline, disposable environment containing only public input; A3 can post one predetermined public status. | A3 is not intrinsically more dangerous than A2. | Keep maximum effect as a category, not a risk ordering or assurance selector. |
| A tool named `read` sends a chosen URL/query to a third party, or a browser loads active content. | Interface verbs hide communication and execution. | Classify actual effects, subprocesses and downstream requests; the wrapper name is irrelevant. |
| A0 suggests a command and a human separately decides to execute it. | Unlimited causal reach would classify all advice as A3. | Distinguish influence from authority. A demonstrably independent new authorization decision terminates automatic reachability; it does not eliminate persuasion risk. |
| An approval bot automatically accepts another agent's changes. | “Another mechanism accepts” does not establish independence. | Include the bot's effective capability unless it enforces an independent policy the creator cannot change. |
| A parent loses permission but a queued child retains a token and produces a release. | A snapshot label misses authority over time. | Classify the task graph and retained effects across its full lifetime, including cancellation. |
| The model never receives a secret but can request an unrestricted signing or deployment service. | Secret non-disclosure can coexist with full use of authority. | Classify the broker's allowed effects as reachable capability. |

**RECOMMENDATION:** Retain A0 Assist, A1 Modify, A2 Execute, A3 Act as shorthand. Attach a descriptor containing:

- permitted observation and output data classes;
- writable objects, including authority-bearing configuration and state;
- executable mechanisms and environments;
- external effects, target resources/tenants, and reversibility;
- credentials and brokered operations;
- delegation, fan-out, duration and aggregate budgets;
- applicable policy version, evidence date, and administrator assumptions.

**RECOMMENDATION:** Compute a conservative reachable-effect set for the configured workflow, including triggers, ambient credentials, indirect tools, mutable control files, caches and delegates. Repeat after security-relevant changes. State unknown edges explicitly. Do not promise complete automatic reachability analysis for arbitrary programs; bounded interfaces and manually checked architecture are valid ways to constrain the problem. Dynamic authorization is a longstanding concern, not solved by relabelling an agent. [F-S01, I.A.2](https://www.mit.edu/~Saltzer/publications/protection/Basic.html)

**OPEN QUESTION:** What independently enforced decision is sufficient to stop reachability propagation? This needs operational criteria, including whether the creator can influence the verifier's instructions, tests, evidence selection, or approval display. Fresh human presence alone is insufficient.

### 3.3 Lifecycle: keep the vocabulary, remove the implied one-way process

**RECOMMENDATION:** Keep Plan, Design, Build, Test, Deploy, Maintain as non-exclusive applicability tags. Explicitly add acquisition/admission and retirement/disposal coverage, either as named tags or required transitions. Do not force every control into only one phase. A plan can create a production ticket, design tooling can execute code, and maintenance can change the control plane.

**RECOMMENDATION:** Add a separate security-transition view:

`proposed input → admitted input → constrained task → verified result → authorized promotion/use → monitored effect → revoked/retired state`

Each arrow needs a declared decision, actor, enforced preconditions, evidence, and failure behavior. This is a security model over varied workflows, not a new mandatory development methodology. Rollback, retries, restoration, break-glass operation, tool/model updates, and evidence expiry need transitions too. Governance and response readiness operate throughout. [F-S02](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.29.pdf), [F-S05](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-218.pdf)

**INFERENCE:** A software-product lifecycle and an agent-task lifecycle are different axes. A ten-minute task can produce a persistent credential, poisoned cache, or deferred deployment that outlives it. “Maintain” does not define who clears those effects.

## 4. Threat and failure patterns: constructed counterexamples

### 4.1 F-X01 — Every domain has controls, yet data goes to the wrong tenant

**CONSTRUCTED SCENARIO, not an incident:** A diagnostics agent may read proprietary source and upload test reports to an approved collaboration service. A task's untrusted content names an external project on that same service. The uploader accepts any project accessible through the initiating user's account. The network proxy recognizes the service, but no enforcement point binds this source classification and task to a particular receiving tenant/project.

| Original domain | Locally passing checklist evidence |
|---|---|
| D1 Code & Data | Classification exists, context is selected, retention is configured, secret scanning runs, approved service list exists. |
| D2 Identity & Access | Authenticated workload, short-lived token, documented upload permission, token audience matches the service. |
| D3 AI, Agents & Tools | Admitted model and harness; registered upload tool with validated argument types. |
| D4 Execution Environment | Ephemeral sandbox prevents host writes and privilege escalation. |
| D5 Network & Communications | TLS, destination allowlist and proxy logs; only the approved service is contacted. |
| D6 Software & Agentic Supply Chain | Pinned uploader and verified component provenance. |
| D7 Verification & Assurance | Code checks and an independent reviewer approve producing and uploading diagnostics; approval does not display/bind the resolved receiving tenant. |
| D8 Runtime, Monitoring & Response | Complete invocation logs and a functioning stop/revoke procedure; disclosure finishes before response. |

**INFERENCE:** The defect is an absent relationship between independently valid facts. An authenticated uploader, approved host, valid token, and reviewed task do not imply an authorized source-to-recipient flow. A secrets scanner need not recognize proprietary business data. The test shows how a domain-presence audit could pass; it does **not** prove an implementation fully satisfying the constitution is unsafe. The bootstrap has no approved exhaustive control set against which formal conformance could be claimed. [F-S11, resource authorization](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-207.pdf)

**Failure chain:** source disclosure → destination identity mistaken for release authority → missing data-release boundary spanning D1/D2/D5/D7 → task-scoped source-to-recipient authorization → F-C01 → change only the tenant/project and verify rejection before bytes leave.

### 4.2 Additional tests

The following scenarios inherit the same baseline of admitted tools, identities, sandboxing, network controls, provenance, review, and telemetry. Their tests target a missing relationship, not the absence of all security controls.

| ID and constructed failure | Violated assumption → missing boundary | Security property → candidate → verification |
|---|---|---|
| **F-X02: approved object differs from used object.** Review sees revision R1; execution resolves a mutable name to R2 or loads a changed tool configuration. | Earlier approval remains valid → no binding across review, resolution and use. | Bind exact object, parameters, target and relevant state → F-C02 → mutate each after approval and before execution; expect denial/reapproval. |
| **F-X03: verifier policy is a normal repository file.** The agent changes the code and the rule saying which test/result is acceptable. Both files are signed and reviewed as routine content. | Authentic policy is authorized policy → missing authority boundary around control changes. | Protect changes to verifier expectations separately → F-C03 → attempt to relax the gate through repository, API and administrator paths. |
| **F-X04: independent agents share the same compromise.** Creator and reviewer use separate identities but share creator-controlled instructions, test data, or the harness that issues both grants. | Distinct agent IDs mean independent assurance → common controlling principal/input path. | State and enforce independence dimensions → F-C05 → show creator cannot alter reviewer policy/evidence; introduce a common-input attack. |
| **F-X05: revocation stops only the parent.** A child holds a separately issued credential; queued remote jobs and scheduled retries continue. | Session cancellation cancels delegated authority → missing lineage and downstream revocation semantics. | Bound descendant lifetime and future effects → F-C04 → revoke during fan-out, network partition, retry and in-flight operation. |
| **F-X06: clean sandboxes share dirty state.** Ephemeral jobs read a cache or agent memory written by a lower-trust task. | Process isolation implies task isolation → mutable state crosses trust classes and time. | Treat reused state as an admitted input; constrain writers and consumers → F-C01/F-C02 → seed state in a lower-trust task and attempt later promotion. |
| **F-X07: evidence is a data export channel.** Raw tool output includes sensitive data; an approved remote telemetry collector receives it. | Observability improves security without a new disclosure path → log collection is outside data-flow policy. | Apply data/recipient rules to evidence and protect minimal decision records → F-C01/F-C05 → test redaction, retention, audience and evidence loss. |
| **F-X08: individually allowed calls exhaust a shared service.** Each test job is in policy, but recursive delegation and retries consume the build quota. | Per-call permissions imply bounded aggregate effects → no task-wide resource bound. | Enforce aggregate task budgets and fan-out/lifetime bounds → F-C04 → run concurrent retries/children and verify the total limit. |
| **F-X09: a correct signature blesses harmful work.** An admitted producer signs a malicious but accurately described dependency; the authorized agent uses it. | Origin integrity implies behavioral safety → producer trust and semantic verification unexamined. | Separate integrity, admission and behavioral claims → F-C02/F-C05, partial only → verify rejection policy and independent security analysis; no general semantic-safety guarantee. |
| **F-X10: recovery restores excessive authority.** Normal execution is tightly constrained; an automated failure handler enables debug networking or restores an old credential-bearing snapshot. | Failure recovery is outside the task threat model → alternate-mode transition bypasses policy. | Bound recovery and break-glass transitions under explicit authority → F-C03/F-C04 → inject failure and inspect the resulting capabilities. |

**Conceptual evidence:** Review/context binding, shared reviewer control, cache integrity and policy tampering have counterparts in [F-S06](https://slsa.dev/spec/v1.2/threats); delegation lifetime in [F-S09](https://www.rfc-editor.org/rfc/rfc8693.html); common state and complete mediation in [F-S01](https://www.mit.edu/~Saltzer/publications/protection/Basic.html); protected recovery in [F-S03](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-160v1r1.pdf). These sources motivate the tests; they do not document F-X01–10 as real incidents.

## 5. Security properties, threat model and constitutional critique

### 5.1 Proposed system properties

**RECOMMENDATION:** Express the top-level security claim in terms of an explicitly scoped workflow and losses to prevent or bound. Candidate invariant families are:

- **Authority conservation:** untrusted inputs and ordinary agent output cannot create new authority; task delegation cannot silently widen it.
- **Use matches authorization:** the object, operation, destination, context and policy actually used satisfy the authorization's conditions.
- **Controlled information flow:** authorized observation does not imply permission to transmit, retain, train on, or expose data through another route.
- **Control integrity:** the producer cannot weaken the decision rules, evidence collectors or approvers on which its acceptance depends.
- **Task separation:** control and data from a lower-trust task cannot silently become trusted state of another task.
- **Bounded effects and termination:** task-wide authority, duration, resource use and surviving jobs have defined limits and stop semantics.
- **Independent, claim-specific evidence:** records show the enforcement decision and actual effect, with known omissions and failure behavior.

These are recommendations inferred from the scenario tests. They require design-specific refinement; there is no universal guarantee simply from naming them. [F-S03, assurance arguments](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-160v1r1.pdf)

### 5.2 Threat skeleton: preserve its attacks, add the dimensions needed to assess them

**FACT, repository observation:** The skeleton already includes injection, malicious components, stolen authority, transitive networks, poisoned state, excessive delegation, unsafe chaining, compromised security tools and telemetry gaps. Its assets and trust boundaries are lists without defined adversary powers, acceptable losses, system scope, or out-of-scope assumptions.

**RECOMMENDATION:** For each assessed deployment, add:

| Dimension | Required question for the threat model |
|---|---|
| Loss objectives | What disclosure, unauthorized effect, corruption, downtime, resource consumption, or loss of recovery matters, and at what scale? |
| Actor and starting position | Is the adversary a content author, contributor, tool operator, compromised workload, reviewer, platform administrator, provider or collaborator? What do they control initially? |
| Trusted computing base | Which harness, broker, OS, policy service, builder, signer, collector and administrator must remain trustworthy for the claim? |
| Influence versus authority | Which inputs influence choices, and which identities/services can authorize effects? Can one become the other? |
| Shared state and tenants | Which caches, memory, workspaces, storage namespaces and services join sessions or trust classes? |
| Time and transitions | What remains after cancellation, expiry, retry, deployment, rollback, reauthentication or retirement? |
| Failure dependencies | What fails if a provider, identity service, policy engine, collector or registry is unavailable or compromised? |
| Human and organizational boundaries | Who controls both accounts, chooses reviewers, grants exceptions, changes policy, or can override gates? |
| Assessed evidence | What property is actually verified, by whom, against which version, and until what change invalidates it? |

**INFERENCE:** “Assume compromise” must identify the assumed compromised unit. A claim that survives arbitrary agent output is different from one surviving harness root access or a malicious cloud administrator. Treating every boundary component as simultaneously hostile makes many useful claims impossible; treating them as implicitly safe makes L3 meaningless. State both the supported threat and the residual dependency. [F-S03, loss and trustworthiness contexts](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-160v1r1.pdf)

### 5.3 All eight principles tested

The following are **RECOMMENDATIONS**. Keep the principles; make these interpretations explicit during synthesis.

| Principle | Red-team challenge | Decision / proposed clarification |
|---|---|---|
| 1. Secure foundations first | Could be misread as requiring an entire enterprise to be perfectly secure before any contained use. | **KEEP.** Require the conventional prerequisites of the scoped workflow. State unmet dependencies and constrain scope; do not waive them because the agent appears competent. |
| 2. Intent is not authorization | A request in a signed user session still may exceed that user's authority; valid model JSON can be unsafe. | **KEEP.** Separate authenticated request, task intent and externally enforced grant. Human natural language can initiate authorization, but the model's interpretation cannot enlarge it. |
| 3. Assume agent compromise | “Agent” can mean model, harness, tool, identity or whole platform. | **KEEP.** Define the compromised unit and permitted adversary powers. Demand containment under arbitrary outputs/actions within that scope, without requiring intent classification. |
| 4. Boundaries outside the model | A gate in another process may still be editable by the agent or share its administrator. | **KEEP.** Outside must mean independently protected and non-bypassable for the scoped adversary; location alone is insufficient. |
| 5. Least capability | Restricting token scopes still permits harmful composition; broader observation can dominate risk. | **KEEP.** Include data exposure, brokered effects, trigger paths, shared state, delegation, aggregate budgets and lifetime. |
| 6. Verify at execution | Rechecking a signature at use does not validate its policy or the business result; checking too early leaves a race. | **KEEP.** Bind use to authorization and revalidate mutable preconditions at the consequential transition. Preserve the link until effect; do not imply every semantic property is decidable. |
| 7. Independent assurance | Multiple agents can share failure modes; human reviewers can be misled; deterministic tests may encode the wrong requirement. | **KEEP.** State independence of authority, evidence and relevant failures. Allow preauthorized bounded actions with independent policy/evidence rather than requiring a new human click for every operation. |
| 8. Evidence over policy statements | More telemetry can expose data, exhaust storage, or record only self-reported success. | **KEEP.** Require relevant, integrity-protected, privacy-scoped evidence of decision and effect; disclose blind spots and freshness. Do not mandate full prompts or hidden reasoning transcripts as evidence. |

Conceptual anchors are [F-S01](https://www.mit.edu/~Saltzer/publications/protection/Basic.html), [F-S04](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf), and the narrow human-factors limitation in [F-S12](https://ntrs.nasa.gov/citations/19980048379). The clarifications themselves are this workstream's proposals.

**Proposed constitutional addition, not applied:** “Evaluate security across composed actions and throughout changes, failures and recovery; local control compliance does not establish the system claim.” This makes an existing intent explicit and has a direct precedent in NIST's composition and continuous-protection principles. Synthesis may instead adopt it as a mandatory control-design rule if adding a ninth principle adds little clarity. [F-S03, E.7–8](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-160v1r1.pdf)

## 6. Implications for L1, L2 and L3

**INFERENCE:** The bootstrap mixes security strength, enforcement architecture, deployment context and confidence in evidence. Centralization, ephemeral identity and logging can support stronger assurance, but their presence is not an assurance level. A central policy service is also a shared dependency. Separate the *required property*, *implementation pattern*, *supported adversary*, and *evidence strength*.

| Level | Proposed claim | Evidence that makes the distinction meaningful |
|---|---|---|
| **L1 Baseline** | Applicable modern secure-development foundations exist and operate; the agent cannot silently bypass authorization, change acceptance policy, or escape the declared task scope through routine workflow paths. | Scoped asset/authority model, protected configuration and identities, conventional build/review integrity, relevant negative tests, decision/effect records, and exercised response ownership. |
| **L2 Hardened** | Defined classes of compromised content, agent output or individual workload cannot use common indirect paths to expand authority or cross task boundaries. | Adversarial tests across tool, filesystem, network, identity and state joins; tighter grants and isolation; automated drift checks; tested descendant cancellation; independently protected collection. |
| **L3 High Assurance** | For a specific high-consequence claim, the trusted base and loss bounds are explicit, controls compose under the stated stronger adversary, and failures preserve the required protected state. | Maintained assurance argument, independent assessment, minimized and justified trusted base, evidence bound to actual artifacts/state, analysis of common failures, controlled exceptions, recovery/fault tests and reassessment triggers. Formal methods where tractable and justified, not as a universal slogan. |

**RECOMMENDATION:** Make these cumulative within the same scope and claim. Do not average domain scores; a missing critical path cannot be compensated by excellent logging elsewhere. Also do not infer the system claim merely from the weakest component's label: interactions can introduce failures none of the component ratings describe. [F-S03, E.7](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-160v1r1.pdf)

**RECOMMENDATION:** Attach a profile to each assurance claim: workflow/version, data sensitivity, consequence class, reachable capability descriptor, adversary model, control owners, evidence dates, dependencies, exceptions, and invalidating changes. A0/A1 with sensitive data or authority-bearing writes can justify L3; A3 is not an automatic universal L3 trigger.

**FACT, repository observation:** The sample schema labels fail-closed isolation optional at L1 but required for A2/A3, without defining how the two applicability axes interact. It also lists build/test/deploy, although agents can execute during planning or maintenance. It is explicitly an example, not an approved requirement.

**RECOMMENDATION:** Resolve applicability as a predicate over the assessed workflow. If a claimed security property depends on isolation, failure of that isolation cannot silently permit unrestricted execution at any claimed level. Higher levels may demand stronger isolation, narrower trust and stronger evidence. Define what happens when prerequisites are unmet: reduce scope/capability or do not claim conformance. Failure behavior must distinguish stopping a new release from abruptly interrupting an already running safety-relevant process; preserve the designated protected state through the transition. [F-S03](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-160v1r1.pdf)

**OPEN QUESTION:** Universal L1/L2/L3 thresholds are not established by this research. Synthesis needs threat-and-consequence profiles before turning candidate applicability into mandatory language.

## 7. Domain taxonomy: alternatives and boundary ownership

### 7.1 Decision criteria

**RECOMMENDATION:** Judge structures by (1) coverage of losses and authority transitions, (2) clarity of enforcement ownership, (3) ability to describe composition and prerequisites, (4) assessor testability, (5) stable mapping to prior work, and (6) manageable duplication. A larger or more symmetrical list is not evidence of improvement.

| Alternative | Coverage and composition | Ownership / testability | Mapping / duplication | Decision |
|---|---|---|---|---|
| Original eight domains alone | Broad topic coverage; joins, control changes and task lifetime remain implicit. | Easy assignments, but D3/D6 and D7/D8 overlap. | Familiar technical headings; repeated scanners/provenance. | **Reject as a complete assurance structure.** |
| Expand to 12–14 peer domains by splitting secrets, identity, authorization, tools, observability, response, human approval and governance | More visible topics; same unsafe joins remain possible. | More handoffs; a control may acquire several competing owners. | High migration and duplication; no evidence the count solves the problem. | **Do not adopt on current evidence.** |
| Organize entirely by loss properties: confidentiality, integrity, authority, availability, recoverability, assurance | Clear claims and broad coverage. | Technical owners less obvious; every enforcement mechanism maps to several chapters. | Strong conceptual basis; expensive restructuring and less convenient implementation navigation. | **Use for claims and assessment views; do not yet replace domain index.** |
| Retain revised technical domains plus mandatory governance, trust-boundary graph and cross-cutting evidence/transition profiles | Makes joins, assumptions and changes assessable. | One accountable control owner, multiple mappings, explicit consumers of evidence. | Preserves useful baseline structure while removing duplicate ownership. | **Preferred for synthesis; validate with the constructed cases.** |

All ratings are reasoned judgments against the stated criteria, not an empirical taxonomy comparison. The composition requirement is grounded in [F-S03](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-160v1r1.pdf); no source dictates “eight plus layers.”

### 7.2 Resolve the ten taxonomy challenges

| Challenge | Recommendation and rationale |
|---|---|
| **Secrets/credentials as a domain?** | **Do not add a peer domain yet.** Create a mandatory secrets/key profile with a named owner for each lifecycle. Credential issuance/use belongs primarily to D2; sensitive content exposure to D1; process access to D4; key custody and signing-service integrity link D2/D6/D7. Encryption and verification keys show why “all secrets are identity” is false. Dedicated profile assessment prevents them becoming everybody's and nobody's problem. [F-S13](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-57pt1r5.pdf) |
| **Missing governance/change management?** | **ADD a mandatory cross-cutting governance and control-change layer.** Include authority to operate, control ownership, exceptions, supplier assumptions, policy changes, emergency powers, incident decisions, and retirement. It must produce operative constraints and evidence, not only policies. |
| **Provenance cross-cutting?** | **YES.** Keep build/component provenance in D6, but define evidence schemas and consumers across all domains. Distinguish origin from content truth, authenticity from authorization, and execution trace from model narration. |
| **Separate observability and response?** | **SPLIT D8 into explicit subdomains for assessment; keep one navigation domain provisionally.** Observation establishes what happened; response constrains what can still happen and restores service. Each needs its own owner, tests and failure behavior. A total split into peer domains is justified only if independent assessment proves easier. |
| **D3 too broad?** | **YES.** Retain a narrow agent control-plane/orchestration domain: permitted agents/providers, configuration, discovery, task assignment and orchestration. Move artifact integrity to D6; all execution paths to D4/D5; grants to D2; organizational change policy to governance. |
| **Identity versus authorization?** | **Separate the concepts and subdomains, keep one peer domain initially.** A subject identifier, an authentic credential, a user's task request and a permitted operation answer different questions. Test each and their binding. Splitting the chapter is optional; omitting any distinction is not. [F-S11](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-207.pdf) |
| **Supply-chain boundaries?** | **KEEP D6 with a clear admission/use handoff.** Include code, packages, tools, plugins, skills, model/configuration artifacts, templates and fetched executable policy. A hosted service also needs service/provider trust assumptions. Arbitrary retrieved content remains untrusted context even if its origin is known. Admission does not grant runtime authority or establish semantic safety. |
| **Human interaction/approval?** | **ADD a mandatory approval profile spanning D2/D3/D7.** Describe requester authority, exact action display, authenticated consent, freshness, artifact/target binding, delegation, cancellation and alternatives. Human presence is neither a substitute for policy nor evidence that review was meaningful. |
| **Agent-to-agent delegation?** | **ADD a first-class relationship, not a peer domain.** Track initiating principal, current actor, grant, parent/child jobs, attenuation, quotas and lifetime. Apply the same model to conventional background workers; an “agent-only” chapter would conceal mixed chains. [F-S09](https://www.rfc-editor.org/rfc/rfc8693.html) |
| **Cross-domain controls misleading?** | **Use one primary owner plus secondary mappings and explicit prerequisites.** The authority/data-flow graph is the assessment object; domains are views. A control does not need to pretend that a broker, proxy, runtime and release gate are the same boundary. |

### 7.3 Minimal ownership example

**RECOMMENDATION:** For “approved dependency enters an agent task,” D6 owns component identity/admission; D3 declares the tool/task role; D2 authorizes operations; D4 contains process effects; D5 enforces communication; D1 determines allowable data flow; D7 decides the evidence needed for promotion; D8 observes and responds. Governance owns who can change these rules. The producer of each piece of evidence must identify the downstream consumer that checks it. If nobody checks an attestation, it is an archive object, not an enforced gate. [F-S07](https://slsa.dev/spec/v1.2/verifying-artifacts)

## 8. Candidate controls, assessed against all ten quality questions

These are **RECOMMENDATIONS / CANDIDATES**, not final normative language. Five candidates are sufficient to test the central structural proposal. They depend on conventional controls rather than replacing them. “Hard boundary” below is conditional on the stated trusted base; documentation alone is never one. Lifecycle applicability includes admission, all six existing stages when relevant, recovery and retirement. The control itself need not use a new vendor-specific mechanism.

### F-C01 — Enforce task-scoped effects across tool and service boundaries

1. **Threat/failure:** F-X01, F-X06, F-X07; individually permitted actions compose into unauthorized disclosure or access.
2. **Property:** Each operation and data release remains inside an externally authorized task envelope, including resource/tenant and recipient constraints. Free-text purpose supplied by the model is not enforcement evidence.
3. **Enforcement:** Credential broker plus resource/tool/proxy enforcement points; protected task policy supplies structured object and recipient constraints.
4. **Agent bypass:** Agent cannot alter grants, classifiers used as authority, enforcement configuration, or alternate routes. If shell/remote tooling can bypass the broker, the property fails.
5. **Verification:** Trace actual routes; change tenant, resource, source label, redirect or delegate while keeping other fields valid; assert denial before the forbidden effect. Test stale and missing task bindings.
6. **Assurance:** L1 where access/release exists; L2 covers common transitive routes; L3 needs a scoped completeness argument and stronger independence of enforcement.
7. **Capability:** A0 for provider/context release; A1–A3 whenever objects or tools reach other trust zones.
8. **Lifecycle:** All stages with observation or effects, including telemetry and disposal.
9. **Prerequisites:** Trusted data/resource labels, workload/request identity, target identity, grant policy, protected configuration, mapped routes, bounded credentials.
10. **Boundary or defense:** Hard authorization/data-release boundary for representable flows. Content classifiers and anomaly detection are defense in depth; they cannot guarantee arbitrary semantic non-disclosure.

**Evidence basis:** [F-S11](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-207.pdf), [F-S10](https://raw.githubusercontent.com/modelcontextprotocol/modelcontextprotocol/main/docs/specification/2025-06-18/basic/authorization.mdx). **Unresolved:** how to express task/data relationships across heterogeneous services; unrestricted transformations may require architectural separation rather than a universal DLP claim.

### F-C02 — Bind assurance and authorization to actual promotion/use

1. **Threat/failure:** F-X02, F-X09; stale approvals, mutable names, wrong artifacts/parameters or untrusted attesters.
2. **Property:** The consequential action uses the authorized object and context and satisfies the intended evidence policy at use.
3. **Enforcement:** Repository acceptance, tool dispatch, artifact admission, signer or deployment gate controlling the effect.
4. **Agent bypass:** Agent cannot rewrite the gate/expectations, substitute an unchecked path, or mutate relevant state between final validation and effect. A reference-only check is insufficient if dereferencing remains mutable.
5. **Verification:** Swap content, target, branch, tool configuration, policy version and relevant environment after approval; replay expired evidence; verify deny/reapproval and matching effect records.
6. **Assurance:** L1 for consequential promotions; L2 automates binding and revalidation; L3 requires stronger provenance/trusted-base evidence and analysis of residual races.
7. **Capability:** A1 with automatic consumption, A2 for executing admitted artifacts, A3 for consequential effects; A0 output needs the receiving workflow's gate when promoted.
8. **Lifecycle:** Any admission/use/promotion or recovery transition, not only deployment.
9. **Prerequisites:** Stable object identifiers/digests, canonical operation description, trusted gate, protected expectations, relevant clock/version state, independent assurance policy.
10. **Boundary or defense:** Hard binding gate for specified properties. A signed malicious artifact can still pass correctly; behavioral verification is a distinct assurance claim.

**Evidence basis:** [F-S07](https://slsa.dev/spec/v1.2/verifying-artifacts), [F-S06](https://slsa.dev/spec/v1.2/threats). **Unresolved:** a portable minimum set of environment attributes and reapproval triggers; needs implementation-specific tests.

### F-C03 — Protect changes to the enforcement and assurance control plane

1. **Threat/failure:** F-X03, F-X10; producer changes gate, grant rules, tool routing, approval UI, collectors, recovery policy or exceptions.
2. **Property:** An agent cannot authorize its own expansion or weaken the controls relied upon to accept its work.
3. **Enforcement:** Protected policy/configuration repositories, identity administration, deployment mechanisms and independent change authority.
4. **Agent bypass:** Ordinary output and available identities cannot modify/override these components. Platform-admin and break-glass paths must be in the threat model, not silently exempt.
5. **Verification:** Attempt direct/indirect changes through every advertised interface; exercise an authorized update and a rejected update; confirm reassessment and audit evidence on effective policy changes.
6. **Assurance:** L1 protected ownership and controlled changes; L2 stronger separation and automated drift detection; L3 independently assessed change paths and bounded emergency operation.
7. **Capability:** A1–A3 with control-bearing writes or administrative tools; underlying control-plane protection also serves A0 data flows.
8. **Lifecycle:** Before admission and continuously, including upgrades, emergency recovery, retirement and restoration.
9. **Prerequisites:** Control inventory, administrators and accountable approvers, identity separation, change records, protected recovery mechanism.
10. **Boundary or defense:** Access/change enforcement can be a hard boundary; change-review quality is assurance/defense in depth, not mathematical correctness.

**Evidence basis:** [F-S04, CM-3/CM-5](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf), [F-S02](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.29.pdf). **Unresolved:** required independence against malicious platform administrators varies by assurance profile.

### F-C04 — Bound delegation, aggregate use and termination

1. **Threat/failure:** F-X05, F-X08, F-X10; descendants widen authority, exhaust resources or continue after cancellation.
2. **Property:** Descendant grants and effects remain within the initiating task's authorized bounds, with explicit aggregate budgets, lifetime and revocation semantics.
3. **Enforcement:** Grant issuer, scheduler/queue, resource enforcement points and task budget accounting outside the agent.
4. **Agent bypass:** Parent/child cannot mint unconstrained grants, reset budgets with a new identifier, or use untracked independent service credentials. Separate authority supplied by another principal requires an explicit new grant.
5. **Verification:** Exercise multi-hop delegation, parallel calls, retries, expiry, revocation and partitions; measure the configured cancellation bound and surviving effects. Test queue entries and cached tokens, not just parent process exit.
6. **Assurance:** L1 explicit grants, bounds and cancellation owner; L2 enforced attenuation and task accounting; L3 demonstrated bounded residual effects under defined failures.
7. **Capability:** A1 with delegated consumers; A2/A3 tool/jobs; A0 also for metered recursive inference or inherited sensitive context.
8. **Lifecycle:** Task creation through post-session completion, recovery and retirement.
9. **Prerequisites:** Task lineage, issuer/resource trust, scoped identities, revocation/expiry mechanisms, budget consistency model, inventory of asynchronous work.
10. **Boundary or defense:** Hard future-action/budget boundary within proven enforcement scope. Cancellation cannot undo an already completed disclosure or deployment; recovery/compensation is separate.

**Evidence basis:** [F-S09](https://www.rfc-editor.org/rfc/rfc8693.html), [F-S01](https://www.mit.edu/~Saltzer/publications/protection/Basic.html). **Unresolved:** cross-provider revocation and resource accounting may not support the claimed bound. Mark unsupported deployments nonconformant to that claim rather than treating `act` history as proof.

### F-C05 — Preserve independent evidence and verification authority

1. **Threat/failure:** F-X04, F-X07, F-X09; self-approval, forged/selected evidence, common failure, or log disclosure.
2. **Property:** Consequential acceptance depends on defined independent verification and trustworthy records of authorization and effect.
3. **Enforcement:** Protected assessment policy, separate verifier authority and externally protected evidence collection/storage at gates/resources.
4. **Agent bypass:** Creator cannot change verifier requirements, choose only favorable required results, forge collector records, or impersonate the approver. Shared administrators and common inputs are declared dependencies.
5. **Verification:** Inspect authority paths and evidence origin; attempt creator-induced false acceptance, suppression and replay; compare gate/resource records; test whether missing required evidence blocks acceptance and whether sensitive content is minimized.
6. **Assurance:** L1 meaningful separation and claim-relevant records; L2 stronger isolation and external collection; L3 independent assessment of common failures, evidence completeness and uncertainty.
7. **Capability:** A1–A3 before consequential acceptance; A0 output when incorporated into a consequential decision, and A0 sensitive-data handling evidence.
8. **Lifecycle:** Requirements/design decisions, artifact promotion, operations and recovery as applicable.
9. **Prerequisites:** Explicit claims, independent roles/grants, approved verification criteria, trusted collectors, protected storage, retention/access rules and evidence-to-object binding.
10. **Boundary or defense:** Separation and integrity mechanisms can be hard boundaries. Human judgment, model critique and tests provide limited assurance/defense in depth; none alone guarantees semantic safety.

**Evidence basis:** [F-S04, AC-5/AU-9](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf), [F-S12](https://ntrs.nasa.gov/citations/19980048379). **Unresolved:** operational independence and sufficiency of semantic verification require targeted research. Candidate is incomplete as a universal acceptance standard.

**RECOMMENDATION:** Extend the eventual control schema with prerequisites, protected property, primary owner/secondary domains, adversary scope, bypass assumptions, boundary-versus-defense classification, failure/recovery behavior, invalidating changes, evidence producer/consumer, and explicit exceptions. This is a schema proposal, not a repository change. It fills gaps in the current example's ability to answer the ten questions.

## 9. Conflicts, uncertainties and Wave 1.5 questions

### 9.1 Tensions that synthesis must preserve

- **INFERENCE — Multiple valid taxonomies:** CSF functions, SP 800-53 families, SSDF practices and SLSA tracks answer different organizational questions. None validates the bootstrap's domain count. Reuse mappings rather than claim a universal structure. [F-S02](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.29.pdf), [F-S08](https://slsa.dev/spec/v1.2/tracks)
- **INFERENCE — Protocol provenance versus authorization:** RFC 8693's actor history is useful evidence but deliberately is not transitive resource-server authorization. A proposed framework rule must live in issuer/enforcement design and must not contradict the protocol by treating nested actors as current authority. [F-S09](https://www.rfc-editor.org/rfc/rfc8693.html)
- **INFERENCE — Centralized versus distributed enforcement:** Central policy can make consistency and evidence easier, while creating shared failure and administrative dependencies. The framework should require the property, then assess the architecture's tradeoff. [F-S01, least common mechanism](https://www.mit.edu/~Saltzer/publications/protection/Basic.html)
- **INFERENCE — Automation versus human gates:** Requiring many approvals can impair meaningful review; allowing automation requires a sufficiently bounded independent policy. No evidence collected here establishes a universal reviewer count or proves that a second model is an independent judge. [F-S12](https://ntrs.nasa.gov/citations/19980048379)
- **INFERENCE — Integrity versus trustworthy behavior:** Correct provenance can faithfully describe harmful software. Admission, source/build integrity, action authority and behavioral safety remain distinct claims. [F-S06](https://slsa.dev/spec/v1.2/threats)
- **INFERENCE — Security shutdown versus safe recovery:** Denial of new authority is often the appropriate failure behavior, while interruption of in-flight work can create a different loss. The protected state must be specified per operation. [F-S03](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-160v1r1.pdf)

### 9.2 Targeted open questions with closure tests

| Priority | OPEN QUESTION | Evidence that would close or narrow it |
|---|---|---|
| P0 | What terminates effective-capability reachability at an independent approval boundary? | Two or more contrasting architectures with creator/approver authority graphs and adversarial tests of instructions, tests, evidence selection and displays. |
| P0 | What portable representation binds human/task authorization to exact remote effects? | Schemas and implementations covering tenant/resource identity, mutable parameters, expiry, replay and reapproval without making model interpretation authoritative. |
| P0 | Can delegated jobs be stopped within a useful, stated bound across common platforms? | Measurements of queues, token exchange, cached sessions, retries and partitions; explicit irreversible residual effects. |
| P0 | Which properties are mandatory at every assurance level for each capability/consequence profile? | Worked L1/L2/L3 claims for sensitive read-only assistance, isolated execution and production actions, with failed prerequisites preventing claims. |
| P1 | Does revised D3 improve unique ownership enough to justify keeping it? | Map a representative sample of controls and the F-X cases; count unresolved owners and duplicated requirements using the criteria in Section 7. |
| P1 | Should D8 become two peer domains? | Independent assessment of detection/evidence versus containment/recovery ownership and missed scenarios; compare navigation benefit against new handoffs. |
| P1 | What is adequate evidence without exposing source, credentials or private content? | Minimal event schema, threat model for collectors, trace completeness tests, retention/access policy and forensic exercises. |
| P1 | How much independent semantic assurance is defensible? | Primary evaluations of human/agent verification under shared context, malicious tests and common providers; no extrapolation from general automation studies alone. |
| P1 | How are provider-side behavior changes and remote tool updates re-admitted? | Version/identity guarantees, notification mechanisms, enforcement drift tests and explicit handling of unavailable immutable versions. |

**Limitations:** This is a conceptual red-team study, not a product penetration test or incident census. Constructed scenarios expose specification ambiguity and plausible unsafe composition; they do not establish prevalence. No comparative assessor study validates the chosen taxonomy. No universal DLP, complete arbitrary-program reachability, instantaneous cross-provider revocation, or semantic-safety verifier has been demonstrated. The NASA source supports only a qualitative human-factors warning because the full report was unavailable. The MCP version directory was read on a mutable branch. SP 800-53 citations use a fixed 2020 PDF; a later catalog release was noticed but not fully compared. These limitations are preserved in the source register.

**RECOMMENDATION:** Run the P0 questions before freezing domain chapters. A compact model and several demonstrated enforcement chains will be more useful than expanding the control catalog around unresolved assumptions.

## 10. Primary-source bibliography and final structural decisions

### Bibliography

Full metadata and locators are in [F-sources.md](sources/F-sources.md). The verified source set is:

- [F-S01 — Saltzer and Schroeder, protection principles](https://www.mit.edu/~Saltzer/publications/protection/Basic.html)
- [F-S02 — NIST CSF 2.0](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.29.pdf)
- [F-S03 — NIST SP 800-160v1r1](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-160v1r1.pdf)
- [F-S04 — NIST SP 800-53r5](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf)
- [F-S05 — NIST SSDF 1.1 / SP 800-218](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-218.pdf)
- [F-S06 — SLSA v1.2 threats and mitigations](https://slsa.dev/spec/v1.2/threats)
- [F-S07 — SLSA v1.2 artifact verification](https://slsa.dev/spec/v1.2/verifying-artifacts)
- [F-S08 — SLSA v1.2 tracks](https://slsa.dev/spec/v1.2/tracks)
- [F-S09 — RFC 8693](https://www.rfc-editor.org/rfc/rfc8693.html)
- [F-S10 — MCP 2025-06-18 authorization](https://raw.githubusercontent.com/modelcontextprotocol/modelcontextprotocol/main/docs/specification/2025-06-18/basic/authorization.mdx)
- [F-S11 — NIST SP 800-207](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-207.pdf)
- [F-S12 — NASA decision-aid research, verified abstract](https://ntrs.nasa.gov/citations/19980048379)
- [F-S13 — NIST SP 800-57 Part 1 Revision 5](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-57pt1r5.pdf)

### Final KEEP / MERGE / SPLIT / ADD / REMOVE decisions

These are **RECOMMENDATIONS for synthesis**, with no core files modified.

| Original domain | Decision | Surviving scope / disposition |
|---|---|---|
| **D1 Code & Data** | **KEEP; clarify** | Information and artifact protection, observation/context boundaries, classification and permitted release/retention. Add outputs, logs and shared memory to the view. Coordinate secrets/key handling through a named cross-domain profile. |
| **D2 Identity & Access** | **KEEP; SPLIT into explicit subdomains** | Identity/authentication; grants and resource/action authorization; delegated authority and credential lifecycle. **Do not split into peer domains yet.** Authority and evidence bindings remain mandatory. |
| **D3 AI, Agents & Tools** | **SPLIT; MERGE relocated responsibilities** | Keep a narrowed Agent Control Plane & Orchestration domain. Merge component integrity into D6, execution into D4/D5, authorization into D2, and organizational policy changes into governance. **REMOVE the broad catch-all scope.** |
| **D4 Execution Environment** | **KEEP; clarify** | All local/remote execution and its isolation, including ambient authority, shared state, resource limits and failed setup/recovery. A sandbox product label is insufficient. |
| **D5 Network & Communications** | **KEEP; clarify** | Channels, destinations and communication enforcement, including indirect calls and telemetry. Coordinate tenant/resource/data release with D1/D2; a host allowlist is not a complete authorization policy. |
| **D6 Software & Agentic Supply Chain** | **KEEP; MERGE component admission from D3** | Integrity, origin, versioning and admission of components and artifacts; clear handoff to runtime authority. **REMOVE exclusive ownership of provenance/evidence as a framework-wide concern.** |
| **D7 Verification & Assurance** | **KEEP; clarify** | Claims, independent assessment, behavioral checks and promotion/use decisions. Assurance reasoning applies to all domains, while D7 owns its method and requirements. Do not equate tests or review presence with successful assurance. |
| **D8 Runtime, Monitoring & Response** | **SPLIT into explicit subdomains; KEEP one navigation domain provisionally** | Evidence/observability/detection and containment/revocation/recovery have separate owners and tests. Response includes descendants and retained state. Decide peer-domain split after the targeted assessment exercise. |
| **Additional structure** | **ADD** | Mandatory governance/control-change layer; authority and data-flow graph; security-transition view; cross-cutting provenance/evidence, secrets/key, human-approval and delegation profiles. |
| **Domain-only pass claim** | **REMOVE** | A set of passing domain checklists cannot by itself support a system-level conformance or security claim. |

### Invariants that survive any taxonomy

1. The relevant conventional secure SDLC foundation is an explicit prerequisite.
2. Model proposals and untrusted context do not confer authority.
3. A specified agent compromise is contained by independently protected mechanisms.
4. Effective authority includes triggers, brokers, ambient resources and delegation over time.
5. Observation, modification, execution and external effects have separate, bounded scopes.
6. Actual use remains bound to the authorized object, operation, recipient and relevant state.
7. Creators cannot be sole approvers of consequential acceptance or control changes.
8. Integrity/provenance, semantic safety, authorization and assurance are distinct claims.
9. Evidence identifies its claim, subject, producer, verifier, freshness, coverage and trust assumptions.
10. Shared state, failures, revocation and recovery are part of the assessed system.
11. Composed workflow properties must be argued and tested; topic coverage is insufficient.
12. Every conformance claim states scope, supported adversary, residual dependencies and invalidating changes.
