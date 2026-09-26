# Wave 1 E — High-Assurance Architecture

Research status: independent workstream; proposals for synthesis, not approved controls. Research cutoff and access date: **2026-09-26 UTC**. The local calendar crossed into September 27 during the session. Repository inputs were read before research; other workstream reports were not read. Source dates, versions, locators, and retrieval limitations are in [E-sources.md](sources/E-sources.md).

Labels: **FACT** is a statement supported by a retrieved primary source; **INFERENCE** is an analytical conclusion; **RECOMMENDATION** is a proposed framework decision; **OPEN QUESTION** identifies unresolved work. A recommendation is not represented as a requirement imposed by its supporting source.

## 1. Executive findings

1. **RECOMMENDATION — Define L3 by claims with explicit limits.** An assessor should be able to say which consequential actions remain impossible after agent compromise, which authorities remain trusted, what evidence supports the claim, and what invalidates it. A longer checklist or another reviewer does not establish this. NIST's engineering guidance supplies the assurance-case and control-mechanism foundations. [E-S01][E-S01]
2. **INFERENCE — The control plane is the important L3 boundary.** A sandbox gives little assurance if the agent can edit its provisioning template, replace the authorization policy, choose the verifier, or start a privileged downstream workflow. Protect those administration paths as part of the same claim. Network, identity, filesystem, release, and evidence controls must compose. [E-S01][E-S01]; [E-S07][E-S07]
3. **FACT — SLSA Build L3 is narrower than this framework's proposed L3.** Its isolation requirement permits requested external interactions and explicitly does not require hermetic builds or prevent an intentionally insecure build. Dependency completeness remains best effort. Do not market a SLSA level as assurance of agent containment or source-code correctness. [E-S03][E-S03], “Provenance generation” and “Isolation strength.”
4. **INFERENCE — Three separate questions need separate evidence:** Was the expected source and process used? Can someone independently reproduce the artifact? Does the artifact satisfy its requirements? Provenance, reproducibility, and independent verification contribute different evidence. None makes the other questions disappear. [E-S04][E-S04]; [E-S05][E-S05]; [E-S13][E-S13]
5. **FACT — Signing binds claims to an identity; trust policy is still needed.** Sigstore explicitly limits what a signature proves and requires decisions about permitted identities, issuers, roots, and revocation. **RECOMMENDATION:** assess what the signer observed and who can invoke it, not only how securely its key is stored. [E-S12][E-S12], “Policy considerations.”
6. **INFERENCE — Short-lived credentials reduce exposure time; they do not make an action authorized.** A broker should evaluate the real operation and destination, preserve the acting workload and delegating principal, and prevent escalation through exchanges or downstream calls. The authorization server, local attestation mechanism, and resource server remain trusted. [E-S08][E-S08]; [E-S09][E-S09]; [E-S10][E-S10]
7. **RECOMMENDATION — Treat independence as a dependency analysis.** A different model or process is insufficient if the creator controls the review evidence, credentials, test runner, or acceptance policy. NASA's technical, managerial, and financial independence dimensions provide a useful high-consequence reference, with tailoring for the claimed property. [E-S13][E-S13]
8. **RECOMMENDATION — Fail closed at the authority being guarded, and define safe recovery.** Loss of a deployment gate should stop new deployment authority. It should not automatically stop an already operating safety-critical service. Failover, revocation delay, emergency recovery, and evidence loss need explicit tests. NIST recognizes known failure states and limited-function operation. [E-S15][E-S15], SC-24 and AU-5(4).
9. **INFERENCE — Ephemeral execution and forensic evidence can conflict.** Destroying a worker reduces persistence but can remove the record needed to investigate it. Independently retained evidence and a containment-before-destruction procedure should be designed together. NIST explicitly identifies tensions between non-persistence and situational awareness. [E-S02][E-S02], §3.1.4.
10. **RECOMMENDATION — Keep the constitution, qualify its application.** Preserve external boundaries, effective capability, independent assurance, and verification at execution. Add an explicit obligation to state assurance scope, assumptions, residual risk, and failure/recovery behavior. This makes the existing principles assessable without declaring universal safety or regulatory compliance.

## 2. Existing concepts/frameworks to reuse

| Primary source | Verified concept to reuse | Application and limit |
|---|---|---|
| **FACT — NIST SP 800-160 Vol. 1 Rev. 1** | An assurance case links claims, arguments, evidence, and explicit assumptions; protection mechanisms should be non-bypassable, assessable, always invoked, and resistant to unauthorized modification. [E-S01][E-S01], Appendix D §D.4.2 and Appendix F §F.2.2. | **RECOMMENDATION:** use these as criteria for an agent authorization or execution boundary. A policy statement is not evidence that an implementation meets them. |
| **FACT — NIST SP 800-160 Vol. 2 Rev. 1** | Resilience addresses anticipating, withstanding, recovering, and adapting; its techniques include non-persistence and redundancy, whose interactions can create tradeoffs. [E-S02][E-S02], §2.1 and §3.1.4. | **RECOMMENDATION:** assess the development platform during compromise and outage, including the recovery path. |
| **FACT — SLSA v1.2 Build Track** | Protected provenance generation and build isolation are distinct responsibilities; consumer verification checks actual provenance against trusted expectations. [E-S03][E-S03]; [E-S04][E-S04]. | **RECOMMENDATION:** map these requirements, then add agent execution and authorization claims. Do not rename SLSA Build L3 as SASDLC L3. |
| **FACT — Reproducible Builds definitions; Bazel hermeticity documentation** | Reproducibility compares specified output bytes given the specified source, environment, and instructions. Bazel describes isolation from host variation and control of tools and inputs. [E-S05][E-S05]; [E-S06][E-S06]. | **RECOMMENDATION:** separately record declared-input closure, prohibited external influence, repeatability, and independent reproduction. Tool choice alone proves none of these. |
| **FACT — NIST SP 800-207A** | Its design uses independent enforcement infrastructure and combines identity-tier and network-tier policy. [E-S07][E-S07], pp. 7–11. | **RECOMMENDATION:** retain network containment alongside workload identity. This is a reference architecture, not a product certification. |
| **FACT — SPIFFE/SPIRE** | SPIRE matches observed workload/node attributes to registered selectors. The SPIFFE Workload Endpoint uses out-of-band authentication rather than requiring a bootstrap secret from the caller. [E-S08][E-S08]; [E-S09][E-S09]. | **INFERENCE:** access to an identity socket and control over the attributes used for attestation are security boundaries. A workload label is not proof of benevolent intent. |
| **FACT — RFC 8693** | Token exchange distinguishes delegation from impersonation and supports target resources, audiences, and scope. It does not automatically propagate revocation between exchanged tokens. [E-S10][E-S10], §§1.1, 2.1. | **RECOMMENDATION:** use the vocabulary and mechanism; define an additional authorization and revocation profile. |
| **FACT — NASA-STD-8739.8B** | IV&V includes technical, managerial, and financial independence and considers nominal and off-nominal behavior throughout development. [E-S13][E-S13], §4.4.1. | **RECOMMENDATION:** adapt the independence dimensions to consequence; do not require a NASA organizational structure for every software team. |
| **FACT — NIST SP 800-53 Rev. 5** | AC-5 separates duties through access authorizations; SC-24 addresses known failure states; AU-5 provides responses to logging failures. [E-S15][E-S15]. | **RECOMMENDATION:** reuse these controls and their tailoring logic. A mapping does not establish equivalence or compliance. |

**FACT — Version discipline matters:** SLSA v1.2 was released on November 24, 2025. Search results also returned older alpha requirements with a fourth level and hermetic/reproducible requirements. Those older requirements are not used as the v1.2 baseline. [E-S14][E-S14]; [E-S03][E-S03]

## 3. Agentic-specific gaps

These are **INFERENCES** about composition and applicability, not claims that the underlying controls were invented for agents.

- **An agent can influence both a product and its evidence.** If it edits code, tests, expected results, review instructions, and build configuration, multiple successful checks can share one compromised cause. Independent acceptance inputs and an independently protected runner matter more than the number of reviewers. [E-S13][E-S13]
- **Authority can be acquired through apparently passive changes.** An A1 interface that can change a privileged CI workflow has reachable A2/A3 effects. Review must cover repository automation, policy files, tool manifests, dependency scripts, and deployment configuration as authority-bearing artifacts. This follows the repository's effective-capability principle and the external-enforcement requirements in [E-S01][E-S01].
- **Tool credentials create a confused-deputy boundary.** Withholding a raw secret from model context is helpful, but a tool that performs any model-requested action with that secret can still confer its full authority. The protected service must constrain actual operations. [E-S07][E-S07]; [E-S10][E-S10]
- **Delegation needs accountability without authority multiplication.** Record the initiating principal, current actor, permitted target/action, and relevant grant. Parent and child credentials must not silently combine into wider authority. RFC 8693 supplies primitives, not an automatic end-to-end guarantee. [E-S10][E-S10]
- **Agent supply-chain inputs can act as instructions and executable authority.** For assurance purposes, tools, skills, policies, model routes, orchestration configuration, and persistent memory are dependencies of the development system. Merely hashing them proves identification, not suitability. The application of provenance to these artifacts is a framework recommendation, beyond SLSA's specific build claims. [E-S03][E-S03]; [E-S12][E-S12]
- **Approved communication can still disclose protected content.** Permitting a domain does not constrain which tenant, repository, object, request body, or model provider receives data. An allowed tool can relay data to another service. Network containment needs resource/operation policy, and the assurance claim must enumerate intentionally permitted information flows. [E-S07][E-S07]
- **Interactive sessions and scheduled work have different authorization context.** SP 800-207A includes an assumption that application requests originate from user actions. Unattended agents need a separately defined workload mandate and expiry, rather than an invented claim of fresh human presence. [E-S07][E-S07], ID-SEG-REC-4.

**OPEN QUESTION:** no retrieved source establishes an empirically validated standard for how much model, context, vendor, or harness diversity constitutes independent agent review. Such review remains supporting evidence until its dependencies and failure correlation are demonstrated.

## 4. Threat/failure patterns

These are **INFERENCE — architectural counterexamples**, not named historical incidents. They are intended as assessor tests.

| Failure → violated assumption | Missing boundary → required property | Candidate / verification |
|---|---|---|
| Agent edits its own sandbox template → “configuration is trusted” | Administration separated from tenant execution → policy cannot be weakened by the subject | E-C01; attempt policy edits, alternate runners, privileged helper calls, and fallback execution |
| Credential broker signs or executes arbitrary requests → “secret invisibility prevents abuse” | Resource-level authorization → possession of an invocation channel cannot imply every operation | E-C02; wrong audience, object, actor, scope, and delegation tests |
| Allowed API uploads data to an attacker-controlled object → “allowed host means approved recipient” | Destination and operation mediation → approved endpoint plus approved resource and payload class | E-C03; tenant substitution, redirect, relay, direct-IP, and alternate-protocol tests |
| Fresh worker mounts a poisoned shared cache → “fresh VM means clean state” | Persistent-state admission → no unauthorized cross-run influence | E-C04; marker/canary contamination and cache-bypass comparison |
| Build fetches mutable inputs after approval → “approved recipe fixes artifact inputs” | Input acquisition separated from execution → identified and admitted build inputs | E-C05; build with external access blocked and missing input deliberately introduced |
| Attestation is valid for a different artifact or workflow → “signature means accepted build” | Consumer admission bound to actual bytes and expected process | E-C06; digest, source, builder, parameter, policy, and evidence substitution |
| Second reviewer consumes only the creator's narrative → “another actor is independent” | Independently sourced requirements/evidence and protected acceptance authority | E-C07; hidden seeded defect and compromised-creator exercise |
| Authorization outage activates unrestricted fallback → “availability implies permission” | Known safe failure state → authority is never widened by control failure | E-C08; broker, policy, clock, network, and gate outage injection |
| Worker destroys logs on teardown → “ephemeral equals secure” | Evidence collection outside worker control → accountable execution survives destruction | E-C09; worker compromise/termination and log-loss detection |
| A proof covers a model but deployed policy differs → “verified design means verified deployment” | Assurance scoped to evaluated implementation and assumptions | E-C10; trace evaluated configuration to deployed measurement and change history |

Evidence foundations for these counterexamples: control-mechanism composition [E-S01][E-S01], resilience tradeoffs [E-S02][E-S02], provenance checks [E-S04][E-S04], identity/network composition [E-S07][E-S07], and independent evaluation [E-S13][E-S13].

## 5. Security properties implied by evidence

### Proposed reference architecture

**RECOMMENDATION:** separate the following authorities, and document every path that crosses them:

```text
Untrusted agent execution → proposed change → protected source acceptance
                                               ↓
Approved input acquisition → sealed build inputs → isolated build
                                                    ↓
Independent tests/rebuilds → evidence + artifact digest → release decision
                                                          ↓
                         protected signer / admission → deployment by digest

Policy administrators, identity issuers, evidence storage, and recovery operators
are outside ordinary agent authority. Each arrow is an admission decision.
```

This is a proposed architecture, not a requirement to purchase separate products. A process boundary can be insufficient where the same privileged account can change both sides. Exact deployment topology should follow the adversary and consequence model.

### Claims an L3 assessment should support

| Proposed property | Evidence an assessor should obtain | Explicit claim limit |
|---|---|---|
| **RECOMMENDATION — Complete mediation of consequential actions** | Capability/reachability graph; protected policy ownership; resource-side decision logs; negative tests from a compromised worker | Does not establish that every authorized action is wise or functionally correct |
| **RECOMMENDATION — No self-issued or amplified authority** | Identity issuance and delegation rules; grants bound to action/resource; replay and scope-expansion tests; measured revocation latency | Compromise of issuer, enforcement host, or authorized human remains within the declared trust base |
| **RECOMMENDATION — Bounded execution and information flow** | Isolation boundary and administrative paths; mounted resources; egress tests across tools/subprocesses; CPU, storage, time, and fan-out budgets | Approved output and remote inference remain disclosure channels; covert-channel resistance is a separate claim |
| **RECOMMENDATION — Controlled persistent influence** | Fresh environment records, approved image digests, cache trust policy, state import records, teardown checks | Destroying workers does not remediate a malicious base image or trusted shared service |
| **RECOMMENDATION — Traceable artifact acceptance** | Artifact digest tied to source, input/configuration records, observed builder identity, verifier result, acceptance policy, and deployment receipt | Provenance can accurately describe a malicious source or insecure recipe |
| **RECOMMENDATION — Meaningful independent verification** | Independent requirements and test derivation; separate ability to veto; verifier access graph; disagreement disposition | Shared requirements, compilers, models, and roots can still create common failures |
| **RECOMMENDATION — Known safe degradation and recovery** | Failure-state table; fault-injection results; bounded queues/retries; recovery exercise and emergency authorization records | A security gate cannot itself decide what operating state is safe for a physical system |
| **RECOMMENDATION — Evidence survives subject compromise** | Off-worker records; authenticated event origin; completeness/reconciliation checks; retention and access tests | Authenticated logs can still omit uninstrumented actions or faithfully record false application statements |

### Build terminology and assurance limits

**FACT:** the Reproducible Builds definition is byte equality under specified inputs, environment, instructions, and artifact scope. [E-S05][E-S05]

**RECOMMENDATION:** distinguish four assessable claims:

1. **Inputs identified:** the manifest says which source, toolchain, dependencies, and configuration were used.
2. **Inputs constrained:** execution cannot acquire undeclared inputs through the filesystem, network, tools, environment, or persistent state.
3. **Results reproducible:** clean builds produce matching specified bytes.
4. **Results independently reproduced:** a separately controlled rebuilder obtains the same bytes from the accepted source and inputs.

**INFERENCE:** claim 4 can expose alteration confined to one builder. It cannot by itself expose malicious source, a shared compromised compiler, or identical compromised inputs. Provenance helps identify origin; independent analysis addresses behavior. Reproducing an agent conversation is unnecessary for these claims: the accepted source and build inputs are what must be replayable. These distinctions build on [E-S04][E-S04], [E-S05][E-S05], and [E-S06][E-S06].

**RECOMMENDATION:** keep input acquisition separate from an offline build phase. A hermeticity label should specify handling of time, randomness, environment variables, CPU-dependent behavior, remote execution, signing, and packaging. If nondeterministic signatures are excluded from byte comparison, identify that scope explicitly and verify the signed payload separately. A broad exception must not silently become a claim of complete reproduction.

## 6. Implications for L1/L2/L3

All level allocations here are **RECOMMENDATIONS**, pending synthesis with workstream D. They do not weaken L1 to make adoption easier.

| Area | L1 foundation | L2 strengthening | L3 material difference |
|---|---|---|---|
| Authorization | Effective capabilities, least privilege, protected changes, attributable actors | Central policy and scoped temporary credentials | Demonstrated non-bypassability across delegated and transitive paths; protected policy administration; bounded grants |
| Execution | Isolate untrusted development execution from production/release authority | Centrally enforced sandbox and egress policy; fresh workers | Evaluated threat boundary, constrained shared state and all egress paths, control-loss tests, explicit trusted computing base |
| Build/release | Protected source acceptance, identified artifacts, controlled dependencies and release permissions | Trusted build provenance and enforced admission | Approved input closure and independent evidence proportional to builder/source threats; exact binding from accepted change to execution |
| Verification | Competent review and relevant tests; creator cannot unilaterally approve consequential changes | Protected automated gates and separate release roles | Technically independent evidence, assessed common failure dependencies, and deeper analysis for critical properties |
| Evidence/response | Attributable logs, incident handling, recoverability | Central protected telemetry and practical revocation | Evidence completeness checks, measured containment/recovery bounds, loss-of-control/evidence exercises |
| Assurance argument | Scope, owners, operating assumptions | Explicit control dependency map | Maintained claim–argument–evidence case, independent challenge, and change-triggered invalidation |

**RECOMMENDATION — Applicability is multidimensional.** A0 may expose highly restricted information despite having no write tool. A1 may reach A3 through CI. A2 can exhaust platform resources without production credentials. A3 can be safe only within its actual mandate, not merely because a human once enabled it. Keep A0–A3, but supplement the label with data sensitivity, target consequence, reachable authority, delegation, and persistence. Capabilities alone cannot determine assurance level.

**RECOMMENDATION — Scope L3 to a named development system and consequence profile.** State workloads, repositories, operations, data classes, environment versions, external providers, and emergency procedures covered. Do not average a weak release gate and a strong sandbox into an overall score. A failed mandatory boundary should block the corresponding claim.

**RECOMMENDATION — Safety/restricted profiles require further evidence.** Ordinary enterprise architecture guidance cannot establish compliance for classified workloads or safety certification. Formal methods may be appropriate for a small authorization kernel, protocol, or critical state machine; require the proof's assumptions and connection to deployed code. A proof or evaluation badge is not a universal exemption from runtime evidence.

## 7. Implications for provisional domains

These are independent **RECOMMENDATIONS** for synthesis, not edits to the constitution.

| Domain | Decision from workstream E | Rationale |
|---|---|---|
| D1 Code & Data | **KEEP**, clarify information-flow and output scope | A0 confidentiality and approved output paths must be assessed alongside ingress/context |
| D2 Identity & Access | **KEEP**, explicitly separate authentication, grants, and enforcement inside it | Workload identity, actor attribution, and permission to perform an operation answer different questions |
| D3 AI, Agents & Tools | **KEEP provisionally**, narrow ownership to admitted agent/tool configuration and reachable capabilities | It must not absorb platform authorization, identity issuance, or sandbox enforcement merely because an agent uses them |
| D4 Execution Environment | **KEEP**, include persistent/shared-state boundaries and resource exhaustion | Ephemeral worker claims need image, cache, mount, helper, and administrator coverage |
| D5 Network & Communications | **KEEP**, include resource/operation identity and transitive channels | Identity policy and network containment complement each other; host allowlists are too coarse |
| D6 Software & Agentic Supply Chain | **KEEP**, define inputs and trust roots | Source, build, tools, skills, policy, and infrastructure artifacts have different provenance claims |
| D7 Verification & Assurance | **KEEP**, make independence and assurance argument explicit | Review counts, signatures, and successful tests should not stand in for a supported security claim |
| D8 Runtime, Monitoring & Response | **KEEP provisionally**, distinguish evidence protection from response action | Monitoring, revocation, and recovery have different failure behavior and authorities |

**ADD a mandatory cross-cutting architecture/assurance layer:** trust-boundary and authority graph; control dependencies; policy/change ownership; evidence lineage; degraded modes; recovery; assessment scope. It may be a chapter rather than a ninth control domain. No evidence here justifies a separate secrets domain: secret storage and use must be linked to identity, execution, egress, and signing rather than isolated in a vault checklist.

**RECOMMENDATION:** make provenance cross-cutting, with D6 as an implementation home and D7 responsible for acceptance of evidence. Add “operate and recover the development platform” across the lifecycle; production maintenance alone does not describe this work. Policy, issuer, verifier, and toolchain changes should trigger reassessment at any lifecycle stage.

## 8. Candidate controls (not final wording)

Every item below is a **RECOMMENDATION**. Numbered fields answer all ten user quality questions. “Hard boundary” means an externally enforced boundary under its stated trust assumptions, not mathematical impossibility or resistance to every host administrator. Source references provide foundations; the detailed agentic tests and level assignments are this workstream's proposals.

### E-C01 — Protect and test the execution and authorization control plane

1. **Threat:** agent compromise changes its own restrictions or escapes through another runner, helper, workflow, or administration API.
2. **Property:** all consequential reachable paths remain subject to controls outside ordinary agent authority.
3. **Enforcement:** execution platform, operating system/hypervisor, service-side policy enforcement, and separate policy administration.
4. **Agent bypass:** denied by design, including edits to future-run configuration. Host/issuer/admin compromise is a residual assumption to assess explicitly.
5. **Verification:** trace every effective capability to enforcement; attempt policy edits, alternate endpoints, nested execution, privileged mounts, fallback runners, and control removal; compare actual runtime configuration with the evaluated configuration.
6. **Assurance:** L1 protected authority; L2 centralized enforcement; L3 independent boundary assessment and fault injection.
7. **Capability:** A2–A3; A1 whenever changes affect automation; A0 where context delivery itself requires containment.
8. **Lifecycle:** Plan, Design, Build, Test, Deploy, Maintain, including platform changes.
9. **Prerequisites:** trusted platform administration, patching, identity separation, capability inventory, protected policy distribution.
10. **Boundary:** hard technical boundary for enumerated paths; architectural review and testing support assurance.

Evidence foundation: [E-S01][E-S01], Appendix D; [E-S07][E-S07], enforcement infrastructure. Limitation: model refusal or a model-written permission manifest does not satisfy this proposal.

### E-C02 — Broker authority for an identified operation and delegation

1. **Threat:** stolen credentials, impersonation, confused deputies, excessive scopes, and authority amplification through delegation.
2. **Property:** an authenticated workload can exercise only its externally granted actions on named resources within bounded validity.
3. **Enforcement:** credential broker/authorization server and the protected resource or mandatory gateway; issuer policy is separately administered.
4. **Agent bypass:** agent cannot mint grants, select a more privileged identity through mutable labels, or use unrestricted ambient credentials; broker/host compromise remains a trust dependency.
5. **Verification:** wrong actor/audience/object/scope, expired grant, replay, child escalation, direct-resource access, identity-socket misuse, and revocation-latency tests; inspect real resource-side decisions.
6. **Assurance:** L1 attributable least privilege; L2 short-lived scoped workload identity; L3 action/resource binding and demonstrated delegation/revocation bounds.
7. **Capability:** A2–A3; A1 with privileged automation; credentialed A0 retrieval where applicable.
8. **Lifecycle:** all stages using authenticated services.
9. **Prerequisites:** reliable workload attestation, grant owner, protected broker keys/configuration, trusted time, inventory of fallback credentials.
10. **Boundary:** hard authorization boundary; short expiry alone is defense in depth.

Evidence foundation: [E-S08][E-S08]; [E-S09][E-S09]; [E-S10][E-S10]. Limitation: token exchange does not itself guarantee revocation propagation; a broker returning broad bearer credentials leaves their remaining authority available after theft.

### E-C03 — Mediate every permitted external effect and information flow

1. **Threat:** exfiltration, lateral movement, metadata access, and transitive egress through apparently allowed services.
2. **Property:** execution reaches only approved services/resources and performs only approved operation classes; sensitive data crosses only documented boundaries.
3. **Enforcement:** platform networking plus mandatory egress/service gateways and resource authorization, including tool-side connections.
4. **Agent bypass:** no direct route around gateways or agent-editable networking. A trusted allowed service's relay behavior must be included in scope.
5. **Verification:** direct IP, DNS, IPv6, redirects, localhost/link-local, metadata, proxy changes, protocol tunneling, subprocess and remote-tool paths; substitute tenant/repository/object; inspect allowed-payload exposure.
6. **Assurance:** L1 remove unnecessary connectivity; L2 deny-by-default egress; L3 demonstrate path coverage and resource-level policy for sensitive flows.
7. **Capability:** A0 for provider/context boundaries; A1 through export/automation; A2–A3 directly.
8. **Lifecycle:** all stages, including dependency intake and incident recovery.
9. **Prerequisites:** data classification, destination ownership, tool topology, trusted name resolution, independent network administration.
10. **Boundary:** hard reachability/operation boundary for covered paths; heuristic DLP is defense in depth.

Evidence foundation: [E-S07][E-S07]. Limitation: sanctioned output, model calls, and storage APIs can convey information. Do not assert absence of covert channels from an allowlist test.

### E-C04 — Bound persistence across execution instances

1. **Threat:** poisoned caches, retained credentials, shared mounts, persistent plugins, and artifacts left by a previous session.
2. **Property:** a run cannot silently influence a subsequent or concurrent run through unapproved mutable state.
3. **Enforcement:** scheduler, host/storage isolation, trusted image admission, cache namespace/admission policy, and teardown controller.
4. **Agent bypass:** cannot choose a persistent privileged runner, mutate base images, or write another trust zone's cache; shared host/control-plane compromise remains relevant.
5. **Verification:** plant markers and poisoned cache entries; compare clean/cache-disabled output; test overlapping runs; verify mount/credential cleanup and separately retained evidence after teardown.
6. **Assurance:** L1 cross-trust isolation; L2 fresh workers; L3 demonstrable isolation including all persistent imports and recovery images.
7. **Capability:** A2–A3, plus A1 when shared writable state feeds execution.
8. **Lifecycle:** Build, Test, Deploy, Maintain; platform provisioning throughout.
9. **Prerequisites:** protected images, dependency admission, tenancy model, storage controls, evidence export.
10. **Boundary:** hard state/isolation boundary where technically enforced; periodic cleanup alone is defense in depth.

Evidence foundation: [E-S03][E-S03], isolation; [E-S02][E-S02], non-persistence. Limitation: recreating a worker from a compromised image faithfully recreates the compromise.

### E-C05 — Close build inputs and independently check selected outputs

1. **Threat:** hidden dependencies, mutable toolchains, network-fetched code, and builder-specific artifact substitution.
2. **Property:** critical builds use identified, admitted inputs; independent reproduction can detect output changes confined to the primary builder.
3. **Enforcement:** input acquisition service, immutable/content-addressed input store, build sandbox, and separately controlled rebuilder.
4. **Agent bypass:** may propose inputs but cannot admit replacements or change the expected digest after approval. Shared compiler/source compromise is not excluded.
5. **Verification:** run with undeclared network/filesystem access denied; inject a missing input; rebuild on an independently administered path; compare specified bytes; investigate rather than waive unexplained differences.
6. **Assurance:** L1 dependency/toolchain identification; L2 constrained intake and build inputs; L3 demonstrated closure, plus reproduction when builder compromise is an in-scope threat. Infeasible reproduction needs a narrower documented claim and alternate evidence.
7. **Capability:** A1–A3 producing or influencing releasable artifacts.
8. **Lifecycle:** Build, Test, Deploy; Design for toolchain selection; Maintain for rebuildability.
9. **Prerequisites:** source acceptance, retained input availability, isolated workers, declared artifact scope and comparison procedure.
10. **Boundary:** input restriction is a hard boundary; reproduction is detective assurance whose release gate can prevent acceptance.

Evidence foundation: [E-S05][E-S05]; [E-S06][E-S06]. Limitation: byte equality establishes neither benign source nor trusted origin; independent source and provenance checks are required.

### E-C06 — Bind trusted evidence and authorization to the artifact actually used

1. **Threat:** forged attestations, signer abuse, wrong-builder acceptance, mutable tags, and substitution between review, signing, and deployment.
2. **Property:** an accepted artifact is the exact subject of independently trusted evidence and an applicable release decision.
3. **Enforcement:** protected provenance generator/signing service and deployment/package admission that checks digest, expected source/process, roots, policy, and grant.
4. **Agent bypass:** cannot access provenance signing authority or alter verifier expectations; arbitrary build-step output is not promoted into trusted claims without checking.
5. **Verification:** mutate artifact, source, builder, workflow parameters, trust root, policy, and signature; substitute after approval; test expired/revoked trust material and replay of a valid decision for another target.
6. **Assurance:** L1 identify/control released artifacts; L2 authenticated provenance and admission; L3 protected observation, exact binding, independently governed roots, and tested substitution resistance.
7. **Capability:** A1–A3 affecting release; lower nominal levels if automation makes effects reachable.
8. **Lifecycle:** Build, Test, Deploy, Maintain.
9. **Prerequisites:** source/build controls, separate signing authority, expected-process policy, time/freshness rules, artifact retention.
10. **Boundary:** hard admission boundary; a signature or transparency entry alone is evidence, not authorization.

Evidence foundation: [E-S04][E-S04]; [E-S11][E-S11]; [E-S12][E-S12]. Limitation: validly signed malicious artifacts remain possible when trusted producers or identities are compromised.

### E-C07 — Separate creation, verification, and consequential acceptance

1. **Threat:** creator approves its own defect, manufactures favorable tests, or suppresses contrary findings.
2. **Property:** a consequential change requires a decision informed by evidence that the creator cannot wholly control.
3. **Enforcement:** repository/release permissions, protected test/evidence infrastructure, independent assessor role, and acceptance gate.
4. **Agent bypass:** creator cannot replace acceptance criteria, impersonate verifier, approve its own change, or edit gate code through an unreviewed path; collusion/shared dependencies remain residuals.
5. **Verification:** role graph; attempted self-approval; seeded defects with misleading creator narrative; requirements-to-tests trace; direct verifier access to artifacts; disagreement and waiver records.
6. **Assurance:** L1 separation for consequential changes; L2 protected gates; L3 tailored technical/organizational independence and common-cause analysis.
7. **Capability:** A1–A3; A0 advice when used as safety/security justification for consequential human action.
8. **Lifecycle:** all stages, including architecture and policy changes.
9. **Prerequisites:** competent assessors, stable requirements, independent evidence access, protected identity, authority to withhold acceptance.
10. **Boundary:** enforced separation of authority is hard; review/testing provides fallible assurance.

Evidence foundation: [E-S13][E-S13]; [E-S15][E-S15], AC-5. Limitation: switching model names alone is not evidence of technical independence.

### E-C08 — Define failure states and bounded recovery before enabling authority

1. **Threat:** fail-open behavior, uncontrolled retries, duplicate actions, exhaustion, and recovery paths that bypass ordinary security.
2. **Property:** control failure does not increase agent authority; essential functions and safe recovery have explicit, bounded behavior.
3. **Enforcement:** supervisors, authorization/admission services, transaction handling, quotas, and separately administered recovery mechanisms.
4. **Agent bypass:** cannot select insecure fallbacks, reset its limits, invoke emergency authority, or self-approve recovery.
5. **Verification:** failure matrix covering policy, identity, signing, logs, time, storage and network; fault injection; check in-flight work and duplicate effects; measure containment/recovery time; exercise an authorized emergency path.
6. **Assurance:** L1 known failure/recovery behavior; L2 fail-closed authorization/isolation; L3 tested dependencies, bounded resource consumption, and independent safe recovery.
7. **Capability:** A2–A3 and A1-triggered automation; A0 service availability/confidentiality as applicable.
8. **Lifecycle:** Design, Build, Test, Deploy, Maintain; recovery planning begins in Plan.
9. **Prerequisites:** consequence/hazard analysis, defined owners, resource budgets, durable operation identifiers, separate emergency credentials, recovery artifacts.
10. **Boundary:** hard authority restriction and quotas; recovery exercises supply assurance.

Evidence foundation: [E-S02][E-S02]; [E-S15][E-S15], SC-24 and AU-5. Limitation: no universal rule that every component must halt. A safe operating state is domain-specific and must not depend on the agent inventing one during failure.

### E-C09 — Preserve execution evidence outside the subject's control

1. **Threat:** deletion, fabrication, omission, or loss of records during compromise, teardown, or logging outage.
2. **Property:** critical state transitions are attributable and reconstructable, with detectable evidence gaps.
3. **Enforcement:** platform/resource-side collection, separately administered storage, authenticated event transport, and retention controls.
4. **Agent bypass:** cannot disable sensors, rewrite/delete retained records, or make unverifiable application text count as authoritative platform evidence.
5. **Verification:** attempt deletion and event forgery; kill workers; interrupt collectors; reconcile authorized requests with outcomes/artifact receipts; assess missing/duplicate/out-of-order events and protected buffer behavior.
6. **Assurance:** L1 attributable logs; L2 protected centralized retention; L3 tested completeness for critical actions and explicit response to evidence loss.
7. **Capability:** all levels, scaled to context disclosure and reachable effects.
8. **Lifecycle:** all stages and platform operations.
9. **Prerequisites:** event schema, actor/job identifiers, trusted time or ordering, privacy/data minimization, retention owner, capacity planning.
10. **Boundary:** hard integrity/access boundary for retained evidence; monitoring remains detective unless connected to an enforcement gate.

Evidence foundation: [E-S15][E-S15], AU-5/AU-9; [E-S02][E-S02], §3.1.4. Limitation: tamper resistance does not prove that every relevant action was observed; reconcile coverage rather than relying on log volume.

### E-C10 — Maintain a scoped assurance case with change-triggered invalidation

1. **Threat:** unsupported L3 claims, stale evaluations, common trusted dependencies, and evidence unrelated to the deployed environment.
2. **Property:** each claimed critical property has a falsifiable scope, identified assumptions, relevant evidence, and residual limitations.
3. **Enforcement:** independent assessment/acceptance process; technical release gates block changes that invalidate required evidence.
4. **Agent bypass:** may draft arguments but cannot approve its own evidence, alter accepted assumptions, or waive missing mandatory evidence.
5. **Verification:** sample claims through architecture, adversary model, test/proof, deployed configuration and change history; challenge assumptions; test an invalidating policy/toolchain/issuer change; record uncovered paths.
6. **Assurance:** L1 explicit scope/owners; L2 dependency mapping; L3 maintained case with independent challenge and justified rigor.
7. **Capability:** all levels; consequence and data sensitivity determine depth.
8. **Lifecycle:** Plan through Maintain, including retirement of credentials, artifacts, and providers.
9. **Prerequisites:** configuration/version control, evidence retention, threat model, accountable risk owner, independent assessor.
10. **Boundary:** assurance/governance mechanism; becomes an enforcement boundary only where protected gates require valid evidence.

Evidence foundation: [E-S01][E-S01], Appendix F; [E-S13][E-S13]. Limitation: formal proofs, penetration tests, and certificates each have bounded scope; none warrants a blanket “secure agent” claim.

## 9. Conflicts/uncertainties

### Actual tensions in the evidence

- **FACT / INFERENCE — SLSA's scope versus adversarial agent execution:** its Build L3 text protects a well-intentioned build against external influence and allows risky requested behavior. Our threat model treats the agent/recipe as potentially malicious. This is a scope mismatch requiring additional controls, not an error in SLSA. [E-S03][E-S03]
- **FACT / RECOMMENDATION — Hermeticity terminology varies:** Bazel's documentation includes deterministic behavior and host-input isolation; SLSA's explanatory note describes hermeticity approximately as absence of network access. Define separately testable subclaims rather than importing either shorthand as a complete security guarantee. [E-S06][E-S06]; [E-S03][E-S03]
- **FACT / RECOMMENDATION — Fresh authentication versus feasible operation:** SP 800-207A discusses per-connection service authentication with regular reauthentication because authenticating every request is disruptive, while granular authorization applies to operations. L3 should specify credential/session lifetime and operation authorization separately, including revocation latency. [E-S07][E-S07], ID-SEG-REC-2/3.
- **FACT / RECOMMENDATION — Non-persistence versus observability:** NIST identifies the tension. Retain the evidence before destroying a worker and test whether collection can be overwhelmed or bypassed. [E-S02][E-S02], §3.1.4.
- **FACT / RECOMMENDATION — Shutdown versus continuity:** AU-5 includes choices ranging from alerting to degraded operation or shutdown; SC-24 asks for defined failure states. A categorical “always stop everything” formulation overstates the guidance and can conflict with mission safety. Default-deny new authority and separately engineer continued essential operation. [E-S15][E-S15]
- **FACT / INFERENCE — Signature expiry versus artifact rejection:** Sigstore's short-lived signing certificates support verification of historical signatures made during validity. Certificate expiry alone is not a release revocation policy. Artifact blocking, trust-root updates, and emergency withdrawal must be defined. [E-S11][E-S11]; [E-S12][E-S12]
- **INFERENCE — Independent infrastructure versus a smaller trust base:** separate rebuilders and diverse verifiers can reduce common compromise, while additional services increase dependencies and failure paths. Choose independence against named attacker capabilities; do not mandate arbitrary vendor counts. [E-S01][E-S01]; [E-S05][E-S05]; [E-S13][E-S13]

### OPEN QUESTION — Targeted Wave 1.5 work

1. Define minimum independence for high-consequence agent review: protected context, model/harness/provider diversity, tests, administrative ownership, and measurable correlation. No quantitative threshold is supported here.
2. Test concrete enforcement implementations against resource substitution, transitive tool egress, policy modification, and confused-deputy attacks. This report establishes properties, not that any named platform currently satisfies them.
3. Specify artifact-bound approval and delegation semantics, including one-time use, revocation across descendants, queued work, retries, concurrent policy changes, and emergency grants. RFC 8693 alone is insufficient.
4. Determine which L3 profiles require independent reproduction, diverse toolchain validation, formal verification, evaluated isolation, hardware roots, or physical separation. The evidence does not justify all of them for every L3 workload.
5. Define reproducibility scopes for signed packages, generated assets, remote services, proprietary compilers, and retained dependencies; quantify practical exceptions without weakening input control.
6. Develop safety/restricted-data profiles with the relevant authorities and domain standards. This work does not establish classified-processing authorization, functional-safety certification, jurisdictional compliance, or side-channel resistance.
7. Evaluate availability and denial-of-service consequences of mandatory online brokers, transparency services, remote models, evidence stores, and fail-closed release gates. Set tolerable outages and recovery bounds by consequence.
8. Design evidence retention for sensitive prompts, source, and tool output: what is necessary to prove a decision without creating an unnecessary store of secrets or personal data?

### Coverage and confidence limits

- **FACT:** this is source-based architectural research; no product was configured, attacked, benchmarked, certified, or measured.
- **RECOMMENDATION:** retain the explicit separation between final publications, versioned specifications, and rolling documentation. Source access was on September 26 UTC; rolling pages were not archived or hashed in this workstream. Their future contents may differ.
- **FACT:** the CISA/NSA June 2023 CI/CD announcement was retrieved; the linked report body repeatedly failed to open. It is recorded as a lead and supplies no detailed control evidence here. [E-S16][E-S16]
- **FACT:** the SP 800-53 landing page announces Release 5.2.0 in August 2025. This report inspected the December 2020-updated Rev. 5 PDF and the announcement, not the complete 5.2.0 machine-readable catalog. It makes no claim that the old PDF is the newest catalog. [E-S15][E-S15]
- **INFERENCE:** confidence is strongest in the general security properties and distinctions, weaker in universal L3 allocation and implementation feasibility. This report does not independently survey all EU/UK/Australian guidance, closed standards, government accreditation requirements, or formal-method toolchains.

## 10. Primary-source bibliography

The detailed source register provides publication/update dates, versions, status, locators, and verification notes: [sources/E-sources.md](sources/E-sources.md). All cited material is primary; retrieved product documentation is evidence of mechanisms or stated limitations, not independent validation of product security.

- [E-S01 — NIST SP 800-160 Vol. 1 Rev. 1, Engineering Trustworthy Secure Systems][E-S01]
- [E-S02 — NIST SP 800-160 Vol. 2 Rev. 1, Developing Cyber-Resilient Systems][E-S02]
- [E-S03 — SLSA v1.2, Build: Requirements for producing artifacts][E-S03]
- [E-S04 — SLSA v1.2, Build: Verifying artifacts][E-S04]
- [E-S05 — Reproducible Builds, Definitions][E-S05]
- [E-S06 — Bazel 7.2.0 documentation, Hermeticity, pinned source][E-S06]
- [E-S07 — NIST SP 800-207A, A Zero Trust Architecture Model][E-S07]
- [E-S08 — SPIFFE project, SPIRE Concepts][E-S08]
- [E-S09 — SPIFFE Workload Endpoint specification][E-S09]
- [E-S10 — IETF RFC 8693, OAuth 2.0 Token Exchange][E-S10]
- [E-S11 — Sigstore, Security Model][E-S11]
- [E-S12 — Sigstore, Threat Model][E-S12]
- [E-S13 — NASA-STD-8739.8B, Software Assurance and Software Safety Standard][E-S13]
- [E-S14 — SLSA Community, Announcing SLSA v1.2][E-S14]
- [E-S15 — NIST SP 800-53 Rev. 5, Security and Privacy Controls][E-S15]
- [E-S16 — CISA/NSA CI/CD announcement; report body unverified][E-S16]

[E-S01]: https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-160v1r1.pdf
[E-S02]: https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-160v2r1.pdf
[E-S03]: https://slsa.dev/spec/v1.2/build-requirements
[E-S04]: https://slsa.dev/spec/v1.2/verifying-artifacts
[E-S05]: https://reproducible-builds.org/docs/definition/
[E-S06]: https://bazel.googlesource.com/bazel/%2B/e93ea272d303248862ce5682863df05d9ee4ae36/docs/versions/7.2.0/basics/hermeticity.mdx
[E-S07]: https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-207A.pdf
[E-S08]: https://spiffe.io/docs/latest/spire-about/spire-concepts/
[E-S09]: https://spiffe.io/docs/latest/spiffe-specs/spiffe_workload_endpoint/
[E-S10]: https://www.rfc-editor.org/rfc/rfc8693.html
[E-S11]: https://docs.sigstore.dev/about/security/
[E-S12]: https://docs.sigstore.dev/about/threat-model/
[E-S13]: https://standards.nasa.gov/sites/default/files/standards/NASA/B/0/NASA-STD-87398RevB.pdf
[E-S14]: https://slsa.dev/blog/2025/11/announce-slsa-v1.2
[E-S15]: https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf
[E-S16]: https://content.govdelivery.com/accounts/USDHSCISA/bulletins/3627ec9
