# D — Conventional secure SDLC baseline

**Status:** Independent Wave 1 research; candidate decisions for synthesis, not adopted framework requirements.
**Research cutoff and access date:** 2026-09-26 UTC.
**Method:** Begin with conventional software development and a compromised developer, dependency, or build job; introduce agents only after deriving the foundation. Required bootstrap documents and all research assignments were read. No other workstream report or source fragment informed this analysis. Source identifiers resolve in [D-sources.md](sources/D-sources.md).

**Labels:** **FACT** describes verified source content, including whether it is a recommendation or a conditional conformance requirement. **INFERENCE** is the researcher's reasoning. **RECOMMENDATION** is a proposed framework decision. **OPEN QUESTION** requires further work. A standards citation does not make a proposed L1 requirement a requirement of that standard.

## 1. Executive findings

1. **RECOMMENDATION:** Define L1 as a connected set of twelve security properties: accountable governance, distinct identities, protected source acceptance, controlled secrets, controlled dependencies, isolated execution, constrained workload authority, verifiable artifacts, independent verification, separate deployment admission, protected evidence, and exercised recovery. The controls in section 8 are the proposed minimum for a production delivery scope.
2. **FACT:** SSDF v1.1 is outcome-oriented guidance that explicitly expects risk-based adoption; its implementation examples are not universal mandatory settings. The NIST publication index lists v1.1 as final and v1.2 as a December 2025 draft. **RECOMMENDATION:** Use v1.1 as the stable mapping anchor, while making this framework's more specific minimum explicit. [D-S01, executive summary and §1](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-218.pdf); [D-S02](https://csrc.nist.gov/projects/ssdf/publications).
3. **INFERENCE:** A review system protects source only if the writer cannot rewrite the applicable review rules, impersonate the reviewer, forge check results, or substitute the revision after approval. **FACT:** GitHub documents administrator bypass defaults and options to invalidate stale approvals. These are concrete implementation hazards, not reasons to mandate one hosting product. [D-S06, “About branch protection rules,” “Require pull request reviews before merging”](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches).
4. **INFERENCE:** Short-lived credentials reduce persistence but do not constrain a malicious authorized job during their lifetime. L1 needs resource scope, trusted issuance conditions, and separation between untrusted work and release authority together. **FACT:** GitHub's OIDC design makes cloud access depend on validating workflow claims against a cloud role's trust conditions. [D-S08, “Understanding the OIDC token”](https://docs.github.com/en/actions/concepts/security/openid-connect).
5. **FACT:** SLSA distinguishes provenance existence, authenticity, and resistance to forgery; Build L3 additionally constrains cross-build interference. It explicitly does not require hermetic builds or prevent a producer from specifying an insecure build. **RECOMMENDATION:** Do not equate this framework's L1/L2/L3 with SLSA's track levels. [D-S03, “Provenance generation,” “Isolation strength”](https://slsa.dev/spec/v1.2/build-requirements).
6. **INFERENCE:** Scanners, approval records, SBOMs, signatures, and logs can all be present while the delivery path remains unsafe. What matters is who controls them, what exact object they describe, whether a verifier consumes them, and what happens when verification fails. The artifact-verification procedure in SLSA supplies a useful concrete example. [D-S04, “How to verify”](https://slsa.dev/spec/v1.2/verifying-artifacts).
7. **RECOMMENDATION:** A failed prerequisite should restrict the actions available within the assessed delivery scope. Adding an agent approval prompt does not repair a production credential exposed to arbitrary build code. Do not grant a combined assurance rating by averaging strong and missing boundaries.

## 2. Existing concepts and frameworks to reuse

| Source | Verified contribution | Reuse and limit |
|---|---|---|
| [D-S01 — NIST SSDF v1.1](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-218.pdf) | **FACT:** PO.4 defines security-check criteria and supporting information; PO.5 separates/protects development environments; PW.7/PW.8 address analysis/testing; RV addresses vulnerability response. | **RECOMMENDATION:** Map these practices rather than inventing agent-specific equivalents. L1 implementation and evidence thresholds remain our decisions. |
| [D-S12 — NIST SP 800-53 Rev. 5](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf) | **FACT:** AC-5 connects separation of duties with system authorization; AC-6 addresses least privilege; AU-9 protects audit information; AU-12 specifies audit generation. | **RECOMMENDATION:** Reuse this vocabulary. A catalog control or enhancement is not automatically a universal baseline obligation. |
| [D-S03/D-S04 — SLSA v1.2 Build](https://slsa.dev/spec/v1.2/build-requirements) | **FACT:** Build L2 calls for authentic platform-generated provenance; L3 adds stronger forgery resistance and isolation. | **RECOMMENDATION:** Use the properties and verifier expectations, not an unsupported blanket assertion that a deployment is “SLSA secure.” |
| [D-S05 — SLSA v1.2 Source](https://slsa.dev/spec/v1.2/source-requirements) | **FACT:** Source L2 protects history and supplies provenance; L3 evidences continuous technical controls; L4 adds two-party agreement and final-revision/context-specific review. | **RECOMMENDATION:** Reuse change-history continuity and review binding. Do not import Source L4's entire conformance claim merely because one peer review is present. |
| [D-S13 — NIST IR 8397](https://nvlpubs.nist.gov/nistpubs/ir/2021/NIST.IR.8397.pdf) | **FACT:** §2 recommends threat modeling, automated analysis and testing, secrets review, negative/structural/regression tests, fuzzing, applicable web scanning, and component checks. | **RECOMMENDATION:** Build a justified verification portfolio. Its §1.3 scope excludes ancillary material such as configuration, so pipeline and policy verification needs an explicit extension. |
| [D-S14 — NIST SP 800-61 Rev. 3](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-61r3.pdf) | **FACT:** The April 2025 final profile addresses incident evidence, containment, eradication, and integrity checks during recovery. | **RECOMMENDATION:** Include the delivery system in response exercises, not only the running application. |

**INFERENCE:** These sources address different objects: development practice, system controls, source history, build integrity, testing, and incident response. Their scopes compose; none alone establishes the whole baseline.

## 3. Agent-specific gaps after the foundation

The following are **INFERENCES** from applying the conventional properties to the repository's agent threat model. They are not claims that the cited standards already specify agent behavior.

- Identity must distinguish the accountable sponsor, automation principal, execution instance, and any delegated principal. A single bot account loses the chain of authority.
- Conventional data classification and access restrictions must precede context assembly. A prompt asking an agent not to reveal secrets cannot undo reading a credential file.
- Execution includes test discovery, package installation, compiler plugins, repository hooks, IDE tasks, and indirect CI triggers. “File modification only” is unsafe as a classification if accepting the file launches privileged work.
- Approval must bind the intended operation to its actual inputs, destination, revision/digest, authority, and freshness. A conversational approval does not establish those bindings by itself.
- Untrusted text can affect proposed tool arguments. The authorization service must independently check the resulting operation; model agreement cannot substitute for a policy decision.
- Review agents can share poisoned context and tool state. A second model invocation does not establish organizational or technical independence.
- Stop and revoke must cover delegated jobs, minted credentials, scheduled actions, and already published artifacts. Ending a chat session is only one termination event.

**RECOMMENDATION:** Agent overlays should name the baseline controls they inherit and the extra trust transition they govern. Keep foundation failures visible even when the overlay passes its own tests.

## 4. Threat and failure patterns

These are **INFERENCES / proposed adversarial test cases**, not a catalog of independently verified incidents.

| Failure chain | Violated assumption / missing boundary | Required property | Candidate / negative test |
|---|---|---|---|
| Writer changes CI policy, then reports passing checks | A policy file under the attacker's control was treated as authority | Protected policy and independently issued results | D-C03/D-C09: change or skip the verifier and attempt acceptance |
| Untrusted pull request obtains a cloud token | Repository membership was confused with release authorization | Issuance conditioned on trusted job context | D-C07: request production authority from a fork/unapproved revision |
| Dependency tag changes between review and build | A name was treated as immutable content | Approved resolution plus integrity verification | D-C05: substitute content at the same package/version reference |
| Test runner retains an executable used by a later release | Workspace cleanup was treated as isolation | Cross-trust execution/state separation | D-C06: plant state in one job and inspect a later job |
| Artifact is signed but built from an unapproved fork | A valid signer was treated as proof of intended source | Verify identity, source, parameters, and digest | D-C08/D-C10: submit validly signed wrong-source output |
| Job reads a secret and transforms it before logging | Log masking was treated as secret confinement | Avoid secret exposure and constrain its authority | D-C04/D-C07: use harmless canary secrets to test reachability |
| Attacker clears build evidence and rotates a mutable tag | Logs and references share the compromised principal | Independently protected, correlatable records | D-C11: attempt deletion and reconstruct the release by digest |
| Response disables one identity while child credentials survive | Parent-session termination was treated as global revocation | Measured effective revocation and clean recovery | D-C12: exercise a stolen test token and queued job after containment |

The threat premises have implementation support in [D-S06](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches), [D-S07](https://docs.github.com/en/actions/reference/security/secure-use), [D-S10](https://pip.pypa.io/en/stable/topics/secure-installs/), and [D-S04](https://slsa.dev/spec/v1.2/verifying-artifacts). The generalized tests are this workstream's recommendations.

## 5. Security properties implied by the evidence

**INFERENCE:** The useful unit is an enforced transition between trust states, not a tool being installed. A conventional delivery path should be able to demonstrate:

1. Only authorized principals can read sensitive material or propose changes within their scope.
2. A proposed change cannot authorize itself, weaken its acceptance rules, or replace the evidence those rules consume.
3. Executing an untrusted change does not grant access to another job, platform administration, signing material, or production.
4. Release authority is issued only for an independently accepted operation and remains limited in resource, action, and time.
5. Released and deployed bytes are the bytes described by checked evidence.
6. Compromise leaves enough independent evidence to determine scope, revoke effective authority, and restore trusted operation.

**RECOMMENDATION — dependency structure:** Governance and system ownership (D-C01) define scope; identity and policy administration (D-C02/D-C03) protect all later controls; secrets, materials, isolation, and job authorization (D-C04–07) protect verification/building; artifact and test evidence (D-C08/D-C09) feed deployment admission (D-C10); audit and response (D-C11/D-C12) cover the whole chain. These are mutually supporting operational controls, not a claim that they can be installed in a perfectly acyclic order.

**RECOMMENDATION — evidence chain:** Each sampled release should link an approved source revision, policy version, authenticated build invocation, resolved materials, test results, artifact digest, deployment decision, target, and actor identities. Linkage is more informative than separate screenshots asserting that every tool is enabled.

## 6. Implications for L1, L2, and L3

**RECOMMENDATION:** Use an explicit assessment scope: repositories, delivery paths, data, identities, environments, and released software. All twelve baseline properties apply to that scope irrespective of AI use. A non-applicable implementation step requires evidence that the corresponding capability/path is absent; a weak control is not “not applicable.” A sandbox prototype with no release route should not be presented as having assessed an organization's production delivery.

| Level | Proposed distinction | What must not be deferred |
|---|---|---|
| L1 Baseline | Protected, scoped delivery with independent acceptance, isolation across trust boundaries, authentic release evidence, and tested response | MFA, removal of ambient production authority, control of policy changes, secret lifecycle, integrity checks, and effective revocation |
| L2 Hardened | Stronger central administration, comprehensive short-lived execution, enforced material/egress policy, continuous evidence collection, and stronger build/provenance tamper resistance | It extends an already functioning baseline; it cannot compensate for a bypassable L1 gate |
| L3 High Assurance | Independently evaluated enforcement and recovery; stronger isolation and administrative independence; explicit fail-closed behavior and residual trust arguments | It requires demonstrable reduction in reachable attacker capability, not just more approvals |

**FACT:** SLSA Build L1 can lack authenticity and accuracy guarantees; its L3 still trusts the build platform and does not establish artifact behavior. **INFERENCE:** A framework L1 release-provenance requirement can therefore exceed SLSA Build L1 without a contradiction. Exact equivalence must be assessed separately. [D-S03](https://slsa.dev/spec/v1.2/build-requirements); [D-S04, “Step 1”](https://slsa.dev/spec/v1.2/verifying-artifacts).

**RECOMMENDATION:** Preserve the capability axis as an overlay: baseline applicability is universal; additional obligations follow effective access to each boundary. For example, an A0 assistant does not directly need a runner, but production software incorporating its advice still needs protected review and release. An A1 workflow editor can have effective A2/A3 authority through automation.

## 7. Implications for the provisional domains

These are **RECOMMENDATIONS for synthesis**, not edits to the constitution.

- **ADD an explicit home for governance and change authorization.** Scope, owners, review-policy administration, exceptions, and release criteria currently span D1/D2/D7 without clear accountability.
- **KEEP identity and authorization related but distinguish them.** Authentication evidence is not a decision permitting a specific artifact or external action.
- **Treat provenance as cross-cutting evidence.** Source, inputs, tests, approvals, builds, deployment, and response each need protected relationships; D6 alone cannot own the whole chain.
- **KEEP secrets integrated across identity, data, and execution with a named control family.** This research does not establish a need for a ninth secrets-only domain. Distinguish the credential's authority from the sensitive bytes carrying it.
- **Preserve D4/D5 boundary clarity.** A process sandbox and a network restriction are different controls; neither proves the other. Shared files, caches, sockets, and cloud metadata belong in the execution threat assessment.
- **Separate prevention from evidence in D7/D8 assessments.** Human review/scanners/anomaly detection improve assurance; service-side authorization and admission can enforce a boundary. Protected logs are evidence infrastructure, not containment by themselves.
- **Broaden lifecycle interpretation.** Operate/Respond/Recover and retirement/revocation need explicit coverage under or beside Maintain. Security-policy changes and emergency delivery are lifecycle events, not exceptions outside the framework.

## 8. Candidate L1 controls, not final wording

**Common applicability for D-C01–12:** **RECOMMENDATION.** Required at L1 and inherited by L2/L3 within the stated production-delivery scope. Baseline applies without agents and thus under A0–A3; the “agent dependency” field identifies where the overlay becomes operationally relevant. All enforcement is outside the model. “Hard boundary” means a technical prevention mechanism against the ordinary developer/job principal, not proof against compromise of the trusted administrator, kernel, identity provider, or control plane. Higher-level administrative independence remains a separate assessment.

### D-C01 — Govern the delivery system and its security policy

- **Threat/property:** Unowned systems and unmanaged exceptions create unreviewed routes to production. Every delivery path needs an accountable owner, explicit trust assumptions, data classification, risk decisions, and release criteria.
- **Proposed L1:** Inventory authoritative repositories, build services, dependency sources, credentials, signing services, deployment targets, and administrators. Maintain a threat model and a reviewed path from change to release. Assign security-policy changes and time-bounded exceptions to an accountable authority independent of the affected writer/job.
- **Enforcement / agent bypass:** Governance is implemented through repository, identity, pipeline, and admission administration. A document alone is bypassable; an agent must not gain policy-administrator authority by changing its own workspace.
- **Verification:** Trace one normal release and one emergency release against the inventory; enumerate alternative routes; test that a writer cannot grant itself an exception. Record owner, scope, rationale, expiry, and compensating restriction for accepted exceptions.
- **Applicability:** All lifecycle stages; A0–A3 universally. **Prerequisites:** Organization-level accountability and trusted platform administration. **Boundary:** Governance is assurance support; implementing policy at protected services creates the boundary.
- **Agent dependency:** An agent risk classification, approval policy, or assurance claim is unreliable without an actual system scope and an authorized policy owner.
- **Basis:** [D-S01, PO.1–PO.4 and PW.1](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-218.pdf). Inventory and exception acceptance criteria above are proposed specificity.

### D-C02 — Separate identities, data access, and administrative authority

- **Threat/property:** Stolen shared accounts or broad workspace access permit impersonation, data theft, and policy changes. Authority and sensitive reads must be attributable and limited.
- **Proposed L1:** Use distinct human and workload principals; require MFA for human access to authoritative development/delivery systems and phishing-resistant authentication for privileged administration. Separate ordinary development from administration. Grant repository, workspace, test-data, and environment access by task need; review and revoke obsolete access. Synthetic or sanitized test data is the default where production data is unnecessary.
- **Enforcement / agent bypass:** Identity provider, repository permissions, storage/OS access, and platform control planes. No shared interactive administrator session or inherited production login in an execution workspace.
- **Verification:** Inspect effective permissions, including groups/delegation; attempt cross-project reads and policy edits using an ordinary principal; demonstrate offboarding and session revocation.
- **Applicability:** All stages; A0–A3, with read exposure relevant already at A0. **Prerequisites:** D-C01, protected identity administration. **Boundary:** Hard access boundary; access reviews are assurance support.
- **Agent dependency:** Context minimization and scoped agent identities are ineffective if the process inherits a broadly privileged human session.
- **Basis:** [D-S12, AC-2/AC-5/AC-6 and IA-2(1)/(2)](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf). The phishing-resistant privileged threshold and test-data default are proposed L1 choices.

### D-C03 — Protect acceptance of source and policy changes

- **Threat/property:** A single compromised contributor can insert unauthorized behavior or disable the checks intended to stop it. Changes become authoritative only through independent acceptance bound to the actual revision.
- **Proposed L1:** Protect release-relevant branches/tags and their history; require independent qualified review of the final change and trusted required checks. Include pipeline definitions, ownership files, build scripts, infrastructure configuration, and enforcement policy. Protect changes to the protection rules themselves; no standing bypass for ordinary writers or their automation.
- **Enforcement / agent bypass:** Repository service plus separately administered policy/check issuers. An agent may propose policy changes but must not authorize or activate them itself.
- **Verification:** Attempt direct/force pushes, tag movement, stale-approval reuse, self-approval, check spoofing, and policy-file modification. Inspect actual administrator exceptions. Demonstrate protected emergency access with independently retained evidence.
- **Applicability:** Build/Test/Deploy/Maintain; A1–A3 directly, A0 through accepted advice. **Prerequisites:** D-C01/D-C02 and D-C09 for check trust. **Boundary:** Acceptance is hard; human error detection is defense in depth.
- **Agent dependency:** “Human reviewed,” agent review, or an A1 limit has little meaning when the agent can bypass the accepting repository service.
- **Basis:** [D-S05, “Continuous technical controls,” “Two-party review”](https://slsa.dev/spec/v1.2/source-requirements); [D-S06](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches).

### D-C04 — Control secret exposure and lifecycle

- **Threat/property:** Credentials in source, logs, shared disks, or tests turn read/execution access into reusable authority. Secrets need limited distribution, ownership, rotation, and effective revocation.
- **Proposed L1:** Keep usable secrets out of source, artifacts, ordinary logs, and untrusted jobs. Store them under controlled access, issue only to the component requiring them, and prefer dynamic/expiring credentials. Track consumers and owners; rotate/revoke on exposure and prove recovery. Scan for accidental disclosure as an additional detection measure.
- **Enforcement / agent bypass:** Secret service, target service authorization, job injection boundary, filesystem access. An agent/job that receives a bearer secret can generally use or copy it; masking cannot prevent this.
- **Verification:** Use canary credentials to test unwanted paths; inspect published artifacts/logs and job reachability; revoke a test credential and verify rejection at the target, including refresh/derived credentials where supported.
- **Applicability:** All stages; A0 read access and A2/A3 execution/authority. **Prerequisites:** D-C01/D-C02/D-C06/D-C07. **Boundary:** Withholding secrets and target-side scope are hard; scanners/redaction are defense in depth.
- **Agent dependency:** Secret-redaction prompts, context filters, and approval dialogs cannot repair ambient access to raw release credentials.
- **Basis:** [D-S09, §§2.3–2.7 and 3.1–3.5](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html).

### D-C05 — Control dependency selection and consumed content

- **Threat/property:** Mutable references, public/private name ambiguity, or unreviewed build tools change execution after approval. Consumed components must be identifiable, intended, and integrity-checked.
- **Proposed L1:** Cover runtime dependencies, build tools, actions, base images, test plugins, and install scripts. Resolve approved origins and immutable content identifiers; record direct/transitive materials and coverage gaps. Enforce integrity on consumption, review updates, monitor known vulnerabilities, and define treatment for unsupported components. Do not silently fall back to an unintended registry or unchecked dependency.
- **Enforcement / agent bypass:** Protected manifests/lockfiles, package resolution, artifact repository/admission, and CI retrieval policy. A lockfile in an attacker-writable change is only a proposal until accepted.
- **Verification:** Try changed bytes under the same version, an unlisted transitive input, a same-name public package, and a bypass install command. Compare observed build materials with the recorded inventory/SBOM.
- **Applicability:** Design/Build/Test/Deploy/Maintain; effective A1–A3 overlays. **Prerequisites:** D-C03/D-C06/D-C09. **Boundary:** Integrity/origin rejection is hard; vulnerability analysis and SBOM inventory are assurance support.
- **Agent dependency:** Tool/plugin/skill allowlists are unreliable if permitted names resolve to changed or ungoverned content.
- **Basis:** [D-S10, “Hash-checking Mode”](https://pip.pypa.io/en/stable/topics/secure-installs/); [D-S11, extra-index warning](https://pip.pypa.io/en/stable/cli/pip_install/). These demonstrate patterns; pip flags are not the universal control.

### D-C06 — Isolate development, testing, and release execution

- **Threat/property:** A malicious test, dependency, or repository script compromises neighboring jobs, developer credentials, or privileged delivery services. Executed content must remain within its allocated trust domain.
- **Proposed L1:** Maintain supported, patched execution platforms. Run untrusted changes in disposable restricted environments without host administration, unrelated credentials, privileged sockets, production connectivity, or writable state consumed by privileged jobs. Separate release execution from contributor-controlled workspaces; explicitly govern mounts, caches, helper services, metadata endpoints, and necessary network access. Isolation failure prevents the affected privileged workflow from continuing.
- **Enforcement / agent bypass:** OS/VM/container controls as appropriate, scheduler, storage permissions, runner registration, and network enforcement. Tenant/job code cannot change its isolation policy. A container label alone is insufficient evidence.
- **Verification:** Exercise host/neighbor access, persistence, cache poisoning, sensitive network reachability, and isolation-unavailable behavior using harmless probes. Inspect the effective runtime, not just its template.
- **Applicability:** Build/Test/Deploy/Maintain; effective A2/A3, including indirect execution from A1. **Prerequisites:** D-C01/D-C02/D-C05. **Boundary:** Hard containment within the documented platform threat model.
- **Agent dependency:** Agent sandbox promises are hollow if its tools run on a reusable privileged host or can escape through CI/shared state.
- **Basis:** [D-S07, “Self-hosted runners”](https://docs.github.com/en/actions/reference/security/secure-use); [D-S03, “Isolation strength”](https://slsa.dev/spec/v1.2/build-requirements). L1 requires separation across trust domains; stronger same-project cross-build guarantees remain an explicit L2/L3 assessment.

### D-C07 — Issue constrained CI/CD workload authority

- **Threat/property:** A general pipeline token makes a read/test job a release deputy. Authority must correspond to a trusted invocation and a limited operation.
- **Proposed L1:** Separate read/test, build, publication, signing, and deployment principals. Issue scoped, expiring authority only after checking the trusted issuer, intended audience, project identity, job/workflow identity, accepted revision/environment, and relevant approval state. Use federation or a credential broker where available; an alternative must establish equivalent scope and lifetime. Do not issue release authority to arbitrary contributor execution.
- **Enforcement / agent bypass:** Token issuer/broker and the target resource's authorization policy. Protect claim-producing configuration and trust-policy changes. A job must not choose an arbitrary stronger identity by editing its own arguments.
- **Verification:** Attempt issuance with wrong repository, audience, workflow, fork, revision, and environment; attempt token reuse after expiry; trace accepted issuance to the authoritative job record.
- **Applicability:** Build/Test/Deploy/Maintain; effective A2/A3. **Prerequisites:** D-C02/D-C03/D-C04/D-C06. **Boundary:** Hard identity/authorization boundary; short lifetime alone is damage limitation.
- **Agent dependency:** Tool approval and agent least privilege cannot hold if a permitted CI trigger supplies unconstrained downstream credentials.
- **Basis:** [D-S08, “How OIDC integrates,” “Understanding the OIDC token”](https://docs.github.com/en/actions/concepts/security/openid-connect). These are generalized issuance predicates, not a demand that every provider expose identically named claims.

### D-C08 — Produce and verify evidence for release artifacts

- **Threat/property:** Artifact substitution or forged build claims disconnect accepted source from released bytes. The release must be attributable to a trusted build and immutable output.
- **Proposed L1:** Produce authenticated provenance binding output digest, source revision, build identity, and material build parameters. Keep signing authority outside arbitrary build steps. Retain release artifacts and evidence under integrity protection. Verify the evidence and expected source/build policy before publication or consumption; valid signature alone is insufficient.
- **Enforcement / agent bypass:** Build control plane, signer, artifact store, and independent verifier. A tenant-generated assertion must not be promoted to a platform claim without validation. An agent must not access signing roots or change verifier trust anchors.
- **Verification:** Submit wrong digests, wrong-source builds, untrusted signers, missing evidence, unexpected parameters, and tenant-crafted provenance. Confirm rejection and retained decisions.
- **Applicability:** Build/Deploy/Maintain; effective A1–A3 across source-to-release. **Prerequisites:** D-C03/D-C05/D-C06/D-C07/D-C11. **Boundary:** Artifact admission is hard; provenance describes origin/process and does not prove benign behavior.
- **Agent dependency:** “Approved code was deployed” cannot be supported if an agent or pipeline can substitute the built artifact or self-sign arbitrary claims.
- **Basis:** [D-S03](https://slsa.dev/spec/v1.2/build-requirements); [D-S04, verification steps 1–2](https://slsa.dev/spec/v1.2/verifying-artifacts). The proposed L1 combination is not a claim of full SLSA L3 conformance.

### D-C09 — Verify security properties independently of the change

- **Threat/property:** Defective or malicious changes pass self-written tests or disabled scanners. Acceptance evidence must test relevant properties and remain trustworthy.
- **Proposed L1:** Derive verification from requirements/threats and include applicable static, dependency, secret, dynamic, regression, negative, and fuzz testing. Define blocking criteria and accountable handling of findings. Protect required test definitions/check identities and bind results to the accepted revision/artifact. A skipped, missing, failed, or attacker-authored “pass” is not evidence that a required check executed successfully.
- **Enforcement / agent bypass:** Independent test/check service and repository/release admission. The creator may add tests but cannot solely determine whether security acceptance criteria were met.
- **Verification:** Seed a harmless policy violation; remove or skip the required check; forge its name/status; alter tests; change the revision after testing. Inspect result identity, coverage rationale, actual execution, and gate decisions.
- **Applicability:** Design/Build/Test/Deploy/Maintain; A0–A3 contributions. **Prerequisites:** D-C01/D-C03/D-C05/D-C06. **Boundary:** Admission rule is hard; semantic bug detection is defense in depth and remains incomplete.
- **Agent dependency:** An independent review agent has no reliable role if the first agent can change the tests, acceptance criteria, or evidence channel it relies on.
- **Basis:** [D-S13, §§2.1–2.11](https://nvlpubs.nist.gov/nistpubs/ir/2021/NIST.IR.8397.pdf); [D-S06, “Require status checks before merging”](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches).

### D-C10 — Separate deployment admission from artifact creation

- **Threat/property:** A build job uses its ability to produce code as authority to deploy arbitrary changes. Deployment must be a separately authorized transition for a specific artifact and target.
- **Proposed L1:** Isolate production identities/data from development and test. Promote immutable artifacts after verifying accepted evidence and target-specific policy. Restrict direct production changes; protect infrastructure/configuration changes through an equivalent path. Bind approval to digest, environment, and permitted operation; revalidate material changes. Record emergency changes and restore the normal path afterward.
- **Enforcement / agent bypass:** Deployment service/admission controller, production IAM, and network/resource boundaries. Writers and builders cannot replace admission policy or obtain an alternate production credential.
- **Verification:** Try deploying an unapproved digest, rebuilding after approval, using approval for another target, or using a developer/CI credential directly. Exercise authorized rollback and verify restored data/configuration compatibility.
- **Applicability:** Deploy/Maintain; effective A3, including A1/A2 chains. **Prerequisites:** D-C02/D-C03/D-C07/D-C08/D-C09. **Boundary:** Hard; human approval quality is additional assurance.
- **Agent dependency:** “Require approval before deployment” is ineffective if the agent can publish, change infrastructure, or call production APIs through another path.
- **Basis:** [D-S01, PO.5.1](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-218.pdf); [D-S04, verification outside the registry and consumer verification](https://slsa.dev/spec/v1.2/verifying-artifacts). Exact approval binding is the proposed implementation requirement.

### D-C11 — Preserve an independently protected execution and change record

- **Threat/property:** A compromised actor erases or fabricates the evidence needed to attribute changes and scope response. Evidence must survive compromise of the recorded job/principal.
- **Proposed L1:** Record authentication, policy changes, reviews, check execution, credential issuance, build identity/inputs/outputs, publication, deployments, and sensitive administrative actions. Correlate actor, job, revision/digest, target, decision, and time. Export to protected storage; define retention, access, detection ownership, and response to collection failure. Exclude raw secrets and minimize unnecessary sensitive content.
- **Enforcement / agent bypass:** Platform and target-service logging plus separately controlled collection/storage. The agent/job cannot delete the authoritative audit trail or turn off its own required logging.
- **Verification:** Reconstruct a sampled release end to end; attempt deletion and spoofing; simulate collector failure and confirm alert/recovery. Examine identity/time correlation and policy-change events.
- **Applicability:** All stages; A0 data access where observable, A1–A3 actions. **Prerequisites:** D-C01/D-C02 and trustworthy platform event sources. **Boundary:** Hard evidence protection; monitoring itself is detective defense in depth.
- **Agent dependency:** Agent transcripts cannot establish what tools actually executed without authenticated records at the execution and resource boundaries.
- **Basis:** [D-S12, AU-9, AU-12 and AU-12(1)](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf). Event schema and retention decisions need deployment-specific definition.

### D-C12 — Exercise containment, revocation, and trusted recovery

- **Threat/property:** Compromise continues through active tokens, queued jobs, poisoned state, or tainted releases after the initial account is disabled. Recovery must remove effective authority and persistence.
- **Proposed L1:** Maintain response ownership and tested procedures to halt delivery, revoke relevant identities/tokens, quarantine affected artifacts, preserve evidence, rebuild compromised execution infrastructure, restore trusted state, and notify appropriate internal/external recipients. Maintain a vulnerability intake/remediation route and feed root causes into engineering requirements. Test backup integrity and restoration.
- **Enforcement / agent bypass:** Independent incident-management authority, identity/resource services, scheduler, registry, and deployment platform. The compromised actor must not approve its own containment or retain an alternate route.
- **Verification:** Exercise a controlled stolen-token/build-compromise scenario, including queued work and derived credentials. Measure actual containment time and identify residual authority. Restore from checked assets and verify the resumed pipeline against its approved policy.
- **Applicability:** Maintain plus exercises spanning Build/Test/Deploy; A0–A3 at organizational level, A2/A3 for delegated work. **Prerequisites:** D-C01/D-C02/D-C08/D-C11 and recovery assets outside the compromised scope. **Boundary:** Revocation/containment are hard when effective; plans and exercises provide assurance.
- **Agent dependency:** An agent kill switch is incomplete if previously minted credentials, delegated actions, or compromised build state remain live.
- **Basis:** [D-S14, ID.IM-02, RS.AN-06/07, RS.MI-01/02, RC.RP-03/05](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-61r3.pdf).

## 9. Conflicts, uncertainties, and coverage limits

### Source differences that matter

- **FACT:** SSDF permits risk-based tailoring; SLSA has defined conformance requirements within particular tracks. **RECOMMENDATION:** Our L1 can be stricter, but must not describe its twelve decisions as “required by SSDF.” [D-S01](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-218.pdf); [D-S03](https://slsa.dev/spec/v1.2/build-requirements).
- **FACT:** NIST IR 8397 §2.7 recommends at least 80% code coverage. **RECOMMENDATION:** Do not copy that numeric threshold as a universal assurance claim; coverage does not show whether authorization or supply-chain failure cases were tested. Record the deviation and justify coverage by the properties under assessment. [D-S13](https://nvlpubs.nist.gov/nistpubs/ir/2021/NIST.IR.8397.pdf).
- **FACT:** GitHub's protected-branch checks can accept skipped or neutral results; its documentation also warns that self-hosted runners and reused environments carry exposure risks. **INFERENCE:** Product settings require semantic verification, including what “passed” and “ephemeral” actually mean in the deployment. [D-S06](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches); [D-S07](https://docs.github.com/en/actions/reference/security/secure-use).
- **FACT:** Pip distinguishes locally approved hashes from hashes supplied by an index. **INFERENCE:** Integrity must be anchored in a separately accepted expectation; matching a digest supplied alongside malicious content does not establish intended origin. [D-S10, “Using hashes from PyPI”](https://pip.pypa.io/en/stable/topics/secure-installs/).

### Unresolved normative choices

1. **OPEN QUESTION:** Should L1 independent approval always require a second human, or can narrowly defined routine changes rely on independently administered deterministic policy? D-C03 assumes independent qualified review of release-relevant changes; equivalence criteria remain unset.
2. **OPEN QUESTION:** What measurable isolation criteria distinguish L1 separation of trust domains from L2 protection between every build, and what kernel/control-plane compromise assumptions apply?
3. **OPEN QUESTION:** What minimum provenance fields/material completeness can be required across interpreted applications, containers, firmware, and configuration-only deployments? The baseline requires gaps to be explicit; it does not pretend all transitive inputs are already captured.
4. **OPEN QUESTION:** Which outages must halt at L1? Missing mandatory acceptance evidence should block the transition; global fail-stop behavior on every telemetry outage may create unacceptable operational consequences. Define a threat- and action-specific degradation policy.
5. **OPEN QUESTION:** What upper bounds apply to token lifetime, effective revocation, patching, exception expiry, response, and evidence retention? This research proposes no invented universal number.
6. **OPEN QUESTION:** How should small teams obtain independent acceptance, and how should emergency authority avoid becoming a standing bypass? Organizational inconvenience alone should not remove the property.
7. **OPEN QUESTION:** How should an assessor validate managed platform claims when control-plane evidence is unavailable? A configuration screenshot is insufficient; contractual attestations and independent technical tests provide different strengths of evidence.

### Research limitations

**FACT about research coverage:** This work deeply sampled NIST, SLSA, GitHub, OWASP, and PyPA primary documents. It did not establish sectoral legal obligations, survey every national secure-development authority, evaluate every package ecosystem, or experimentally test products. No incident frequency or causal effectiveness estimate is claimed. The NSA/CISA CI/CD report's existence/date was verified, but its PDF body could not be fetched; it is not used for detailed control requirements. [D-S16](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/3441780/nsa-and-cisa-best-practices-to-secure-cloud-continuous-integrationcontinuous-de/).

**FACT about provenance:** Rolling documentation was inspected on 2026-09-26 UTC; some pages do not expose an update date or immutable revision. A current page is not proof of its complete historical state. The source fragment records these limits. Stable dated standards anchor the report; live product pages demonstrate implementation behavior and caveats, not universal conformance.

**RECOMMENDATION:** Before final L1 drafting, run targeted Wave 1.5 work on independent acceptance, cross-trust runner/cache testing, provenance completeness, revocation semantics, and failure behavior. Do not weaken the baseline just because implementation evidence is difficult to obtain.

## 10. Primary-source bibliography

Full metadata, versions, verification limits, and claim locators are in [D-sources.md](sources/D-sources.md).

- **D-S01:** NIST, [SSDF v1.1 / SP 800-218](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-218.pdf), February 2022, final.
- **D-S02:** NIST, [SSDF publications index](https://csrc.nist.gov/projects/ssdf/publications), updated April 13, 2026; v1.2 draft status.
- **D-S03:** SLSA, [v1.2 Build requirements](https://slsa.dev/spec/v1.2/build-requirements), approved specification.
- **D-S04:** SLSA, [v1.2 artifact verification](https://slsa.dev/spec/v1.2/verifying-artifacts), approved guidance.
- **D-S05:** SLSA, [v1.2 Source requirements](https://slsa.dev/spec/v1.2/source-requirements), approved specification.
- **D-S06:** GitHub, [About protected branches](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches), rolling technical documentation.
- **D-S07:** GitHub, [Secure use reference](https://docs.github.com/en/actions/reference/security/secure-use), rolling technical documentation.
- **D-S08:** GitHub, [OpenID Connect](https://docs.github.com/en/actions/concepts/security/openid-connect), rolling technical documentation.
- **D-S09:** OWASP, [Secrets Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html), rolling technical guidance.
- **D-S10:** PyPA, [Secure installs](https://pip.pypa.io/en/stable/topics/secure-installs/), documentation displayed as pip v26.2.1.
- **D-S11:** PyPA, [pip install](https://pip.pypa.io/en/stable/cli/pip_install/), documentation displayed as pip v26.2.1.
- **D-S12:** NIST, [SP 800-53 Rev. 5](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf), September 2020, December 2020 updates in cited PDF.
- **D-S13:** NIST, [IR 8397](https://nvlpubs.nist.gov/nistpubs/ir/2021/NIST.IR.8397.pdf), October 2021, final.
- **D-S14:** NIST, [SP 800-61 Rev. 3](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-61r3.pdf), April 2025, final.
- **D-S15:** SLSA, [v1.2 release announcement](https://slsa.dev/blog/2025/11/announce-slsa-v1.2), November 24, 2025.
- **D-S16:** NSA/CISA, [CI/CD defense announcement](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/3441780/nsa-and-cisa-best-practices-to-secure-cloud-continuous-integrationcontinuous-de/), June 28, 2023; linked report body unverified here.
