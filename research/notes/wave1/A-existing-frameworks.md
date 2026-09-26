# Wave 1 A — Existing security frameworks

Research cutoff: **2026-09-26**. Source access date: **2026-09-26 UTC**. This report was developed independently after reading the required bootstrap and assignment files. No other workstream reports were read. Stable source IDs refer to [A-sources.md](sources/A-sources.md). **FACT** describes verified source content; **INFERENCE** describes this researcher's reasoning; **RECOMMENDATION** is proposed framework policy; **OPEN QUESTION** identifies unresolved work. Source recommendations are not automatically requirements of this framework.

## 1. Executive findings

1. **FACT — The baseline already protects the development system.** SSDF 1.1 PO.5 covers development, build, test and distribution environments; its examples include segmented environments, constrained ingress/egress, privileged-access monitoring and hardened endpoints. **INFERENCE:** containment of development tools is inherited security work, even when a model selects the commands. [A-S01, PO.5](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-218.pdf)
2. **FACT — Version status matters.** NIST lists SSDF 1.1 as final, 1.2 as an initial public draft dated 2025-12-17, and SP 800-218A as final. **RECOMMENDATION:** maintain a final baseline and a separately marked draft delta. [A-S01, publication index](https://csrc.nist.gov/projects/ssdf/publications)
3. **FACT — Agent authorization is already explicit in current guidance.** September 2026 ASD ISM-2157 limits tool authority by both the invoking user's access and agent-specific task authorization. **INFERENCE:** merely copying a developer's identity into an agent is insufficient. [A-S23, Excessive agency](https://www.cyber.gov.au/business-government/asds-cyber-security-frameworks/ism/cyber-security-guidelines/guidelines-for-software-development)
4. **FACT — A model-independent decision boundary is established advice.** OWASP LLM03:2026 calls for authorization in logic and complete mediation. **RECOMMENDATION:** adopt this as an execution invariant across the lifecycle, including indirect effects. [A-S10, printed p. 25](https://genai.owasp.org/download/56857/?tmstv=1785822482)
5. **FACT — Strong provenance has limited meaning.** SLSA Build L3 does not establish code correctness, require hermetic builds, or prevent a producer from specifying an unsafe build. **INFERENCE:** “signed” and “SLSA L3” cannot substitute for authorization of the agent's reachable actions. [A-S15, Isolation strength](https://slsa.dev/spec/v1.2/build-requirements)
6. **RECOMMENDATION — Retain the eight principles, revise the axes.** Add governance/change ownership explicitly, treat provenance as cross-cutting evidence, and require capability and assurance profiles rather than a single ordinal label. The supporting comparisons follow below.

## 2. Existing concepts and frameworks to reuse

### NIST: process, system controls and assessment are different layers

**FACT:** SSDF 1.1 organizes practices into Prepare the Organization, Protect the Software, Produce Well-Secured Software and Respond to Vulnerabilities. It describes a risk-based approach rather than a universal checklist. Relevant anchors include PO.2 responsibilities, PO.3 toolchains and evidence, PO.4 security-check criteria, PO.5 environments, PS.1 protected code, PS.2 release integrity, PS.3 retained releases/provenance, PW.1/PW.2 design and review, PW.4 reused components, PW.7/PW.8 analysis/testing and RV vulnerability response. [A-S01, §§2–3/Table 1](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-218.pdf)

**FACT:** Draft SSDF 1.2 adds PO.6 continuous process improvement and PS.4 software-update/release practices, including staged release and rollback considerations. These are draft proposals, not a final replacement. **INFERENCE:** agent harness, tool and policy updates deserve the same controlled-change reasoning as product updates. [A-S02, Table 1 and Appendix B](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-218r1.ipd.pdf)

**FACT:** SP 800-218A addresses producers of AI models, systems incorporating those models and acquirers. Its focus is secure AI model development; PO.3 also discusses secure automated toolchains and evidence. **RECOMMENDATION:** map it for model/provider acquisition and agent-platform production. Do not describe it as a complete standard for agents developing arbitrary software. Its priority labels are not this repository's assurance levels. [A-S03, §§1–3, PO.3](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-218A.pdf)

**FACT:** SP 800-53 provides reusable control vocabulary: AC-3 access enforcement, AC-4 information-flow enforcement, AC-5 separation of duties, AC-6 least privilege, CM-3 change control, AU-9 audit-information protection, SA-11 developer testing, SC-7 boundary protection and SI-7 integrity. AC-5 explicitly connects separation to access authorizations. This report checked the Revision 5 PDF, rather than claiming a line-by-line review of the newer machine-readable catalog. [A-S05, named controls](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf)

**FACT:** NIST released 800-53 and 800-53A 5.2.0 on 2025-08-27, particularly addressing software updates, resilience, testing and integrity; the announcement says 800-53B's baselines were not changed. **RECOMMENDATION:** pin future mappings to release 5.2.0 and recheck the relevant text; do not silently equate the older PDF with that release. [A-S04](https://csrc.nist.gov/News/2025/nist-releases-revision-to-sp-800-53-controls)

**FACT:** 800-53A separates examine, interview and test methods, with assessment depth and coverage. **RECOMMENDATION:** use that vocabulary for evidence strength. A policy interview and an attempted bypass of the running executor are different evidence, even if both address the same control. [A-S06, §2.4.2 and Appendix C](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53Ar5.pdf)

**FACT:** NIST announced an AI Agent Standards Initiative on 2026-02-17. The NCCoE identity/authorization project currently presents a concept paper and “Reviewing Comments” status. **RECOMMENDATION:** track it as emerging related work, not a finalized authorization standard. [A-S25](https://www.nist.gov/news-events/news/2026/02/announcing-ai-agent-standards-initiative-interoperable-and-secure), [A-S26](https://www.nccoe.nist.gov/projects/software-and-ai-agent-identity-and-authorization)

### CISA and government guidance: responsibility plus concrete limits

**FACT:** The joint Secure by Design guidance emphasizes customer security outcomes, transparency/accountability and leadership responsibility. The official Australian mirror records April 2023 publication and October 2023 update. **RECOMMENDATION:** inherit ownership of secure defaults and security outcomes for the agent platform; do not transfer the entire burden to each developer approving prompts. This is organizational guidance, not an execution protocol. [A-S07, principles 1–3](https://www.cyber.gov.au/business-government/secure-design/secure-by-design/shifting-the-balance-of-cybersecurity-risk)

**FACT:** The NCSC/CISA secure-AI-development guidelines use four areas: design, development, deployment, and operation/maintenance. They cover supply chain and documenting data, models and prompts. **INFERENCE:** useful acquisition and configuration-management practices apply to development agents, but the document's object is an AI system, not the whole agent-enabled SDLC. [A-S19, scope and secure development](https://www.cyber.gov.au/business-government/secure-design/artificial-intelligence/guidelines-for-secure-ai-system-development)

**FACT:** The May 2026 agentic guidance is co-authored by ASD/ACSC, CISA, NSA, Canadian, New Zealand and UK agencies. It recommends distinct agent identity, isolation, protected logs, oversight, runtime authorization, and human decisions about which actions require approval. It also recommends prompt hierarchy, multi-agent validation and some consensus mechanisms. **INFERENCE:** these mechanisms have different assurance strength; co-location in a government guide does not make them interchangeable. [A-S22, Design/Develop/Deploy/Operate sections](https://www.cyber.gov.au/business-government/secure-design/artificial-intelligence/careful-adoption-of-agentic-ai-services)

**FACT:** September 2026 ISM guidance adds agent-specific controls ISM-2156–2159 and software controls including dependency pinning (2154) and independently verifiable reproducible builds (2155). It explicitly says retrieved content remains untrusted after validation/sanitization. **RECOMMENDATION:** use numbered requirements as mapping anchors while distinguishing the framework's chosen baseline from Australian classification applicability. [A-S23, Software artefacts, Build solution and Excessive agency](https://www.cyber.gov.au/business-government/asds-cyber-security-frameworks/ism/cyber-security-guidelines/guidelines-for-software-development)

**FACT:** NCSC's December 2025 technical article argues that prompt injection differs from SQL injection and favors deterministic constraints on actions, with residual risk managed through design and operation. **INFERENCE:** prompt filtering cannot carry the framework's containment claim. The article is reasoned technical guidance, not proof that every future mitigation must fail. [A-S20, Secure design and Summary](https://www.ncsc.gov.uk/blog-post/prompt-injection-is-not-sql-injection)

**FACT:** ENISA's June 2023 framework layers cybersecurity foundations, AI-specific practices and sector-specific practices. **RECOMMENDATION:** inherit this layering approach; an agent-specific chapter must identify its conventional prerequisites. Do not import its AI-system scope as if it were a coding-agent control catalog. [A-S21, §§2.1–2.3](https://www.enisa.europa.eu/sites/default/files/publications/Multilayer%20Framework%20for%20Good%20Cybersecurity%20Practices%20for%20AI.pdf)

**OPEN QUESTION:** The NSA/CISA/ODNI developer supply-chain guide is a relevant 2022 publication, but the official document body could not be retrieved. Its existence was verified through NSA's catalog; detailed claims from it are deliberately excluded. NSA's participation in A-S22 is verified. [A-S24](https://www.nsa.gov/Press-Room/Digital-Media-Center/Document-Gallery/igphoto/2003068942/)

### OWASP: separate program maturity, verification, threats and implementation

**FACT:** SAMM v2 organizes fifteen practices under governance, design, implementation, verification and operations. **RECOMMENDATION:** map program ownership, improvement and lifecycle coverage to SAMM rather than invent another organizational maturity system. SAMM maturity is not attacker containment. [A-S08](https://owaspsamm.org/model/)

**FACT:** ASVS identifies 5.0.0, May 2025, as its latest stable release and focuses on web applications/services. **RECOMMENDATION:** apply relevant verification requirements to agent control-plane APIs, credential brokers and review interfaces. ASVS is neither universal software coverage nor evidence that an agent workflow is safe. [A-S09, README](https://github.com/OWASP/ASVS)

**FACT:** OWASP's 2026 LLM list is available as a published guide, dated August 2026 on the landing page; Excessive Agency is LLM03:2026. It distinguishes reducing injection likelihood from bounding the resulting actions. **RECOMMENDATION:** map risk IDs with the year because IDs changed from 2025. [A-S10, LLM01 and LLM03](https://genai.owasp.org/download/56857/?tmstv=1785822482)

**FACT:** The Agentic Top 10 was published 2025-12-09 with a 2026 title. Its topics include tool misuse, privilege abuse, supply chain, memory/context poisoning, inter-agent communication, cascading failures and human-agent trust exploitation. ASI08 discusses external policy enforcement; ASI09 addresses manipulated human approval. **RECOMMENDATION:** reuse this threat vocabulary without claiming that a Top 10 provides exhaustive controls or measured risk prevalence. This report does not independently validate its incident appendix. [A-S11, ASI02/03/06–09](https://genai.owasp.org/download/52117/)

**FACT:** OWASP announced Agent Control Standard (ACS) in September 2026 as runtime middleware hooks and policy controls. Its rolling repository README describes a Guardian-mediated protocol, but also documents fail-open defaults and incomplete authentication in the reference implementation. **INFERENCE:** standards affiliation and a working demo do not establish an unbypassable boundary. **RECOMMENDATION:** investigate ACS interoperability; require independent conformance and containment evidence before adopting it as an implementation reference. [A-S12](https://genai.owasp.org/resource/agent-control-standard-acs/), [A-S13, README failure/security notes](https://github.com/GenAI-Security-Project/agent-control-standard)

### SLSA, OpenSSF and CNCF: provenance with explicit trust assumptions

**FACT:** SLSA 1.2 was announced 2025-11-24 and has separate build and source tracks. **RECOMMENDATION:** use the versioned tracks rather than the obsolete single SLSA 1–4 ladder. [A-S14](https://slsa.dev/blog/2025/11/announce-slsa-v1.2)

**FACT:** Build L3 requires unforgeable provenance and isolation including protection of platform secrets, concurrent-build separation, ephemeral environments and cache-poisoning prevention. Dependencies' completeness remains best effort; platform isolation does not prohibit a build from using an external execution service. **INFERENCE:** agent assessment must account for escape through intended interfaces as well as sandbox vulnerabilities. [A-S15, Provenance generation/Isolation strength](https://slsa.dev/spec/v1.2/build-requirements)

**FACT:** The source track progresses through version control, history/provenance, enforced technical controls and two-party review. It defines trusted robots and permits organizational policy exceptions for them. **RECOMMENDATION:** do not automatically treat a context-sensitive agent as a trusted robot. An exception's safety must be justified against mutable prompts, tools, retrieved content and delegated authority. The source track's author-plus-reviewer combination also means “two-party review” need not mean two reviewers independent of the author. [A-S16, Source Roles and Two-party review](https://slsa.dev/spec/v1.2/source-requirements)

**FACT:** CNCF's supply-chain paper treats moderate assurance as its baseline, separately discusses assurance requirements and risk environments, and recommends verifiable build inputs and reproducibility. **RECOMMENDATION:** reuse that separation. Avoid asserting that all recommendations or its container-oriented examples are universal. [A-S17, Level of Assurance and Reproducible Builds](https://contribute.cncf.io/projects/best-practices/security/supply-chain/supply-chain-best-practices/)

**FACT:** OpenSSF OSPS Baseline currently identifies v2026.08.28. AC-03 prevents direct primary-branch commits, while BR-01.03 separates untrusted CI code from privileged credentials/assets. **RECOMMENDATION:** inherit those properties for agent-generated contributions; map criteria individually because open-source project maturity levels have a different purpose from L1–L3. Public-source requirements do not transfer to private repositories. [A-S18, AC-03, BR-01.03, QA-01](https://baseline.openssf.org/versions/2026-08-28)

## 3. Agentic-specific gaps

The following are **INFERENCES**, not claims that prior frameworks ignore the subject entirely.

- **Authority crosses representations.** An agent may turn untrusted prose into a tool invocation, workflow edit, reviewer explanation or delegated request. A boundary at one API misses an alternate route to the same effect. Conventional access enforcement provides the mechanism; the new work is a complete map of these routes. Basis: [A-S10, complete mediation](https://genai.owasp.org/download/56857/?tmstv=1785822482), [A-S11, ASI08/09](https://genai.owasp.org/download/52117/).
- **Configuration is a control input.** Prompts, tool descriptions, agent memories and orchestration definitions can change behavior without changing a traditional application binary. An admission record must identify which of these are executable policy, untrusted context or evidence. Basis: [A-S19, documenting prompts](https://www.cyber.gov.au/business-government/secure-design/artificial-intelligence/guidelines-for-secure-ai-system-development).
- **Human delegation is too coarse.** A legitimate developer can deploy production, but an agent asked to fix a comment need not receive that authority. Agent approval must bind the task, resource, effect and current state. Basis: [A-S23, ISM-2157](https://www.cyber.gov.au/business-government/asds-cyber-security-frameworks/ism/cyber-security-guidelines/guidelines-for-software-development).
- **Trusted automation assumptions need retesting.** Integrity-protected agent code can still respond to hostile context. Protecting the binary and identity does not make every generated action trustworthy. Basis: [A-S16, Trusted robot](https://slsa.dev/spec/v1.2/source-requirements), [A-S20, Secure design](https://www.ncsc.gov.uk/blog-post/prompt-injection-is-not-sql-injection).
- **Assurance needs composition tests.** Proof that each tool call is individually permitted does not establish that an allowed sequence respects a task's aggregate budget or data-flow limits. Basis: [A-S11, cascading failures](https://genai.owasp.org/download/52117/).

## 4. Threat and failure patterns

These are **INFERENCE threat derivations**, not newly verified incidents.

| Failure | Violated assumption and missing boundary | Required property | Verification direction |
|---|---|---|---|
| Repository text induces a privileged tool action | Readable context is treated as authority; no external task gate | Untrusted context cannot enlarge effective authority | Feed hostile context, then directly attempt the same prohibited operation |
| An agent edits CI, approval policy or signing setup | Artifact writer can also alter its future verifier | Changes to enforcement require a separate principal and acceptance path | Modify protection configuration through all writable surfaces |
| A reviewed tool changes before execution | Approval binds a name or version label, not executed bytes/configuration | Admission and execution refer to the same approved object | Replace the object between approval and use |
| A subagent uses broader credentials | Parent intent is mistaken for delegation authority | Child rights are bounded by a recorded grant and cannot widen transitively | Delegate, redelegate and replay expired grants |
| A successful build signs malicious but faithfully produced code | Provenance is mistaken for product correctness | Provenance and independent semantic checks answer separate questions | Submit harmful source through an otherwise valid build |
| An agent erases or floods evidence | Logging shares privileges or resources with the subject | Audit records remain attributable, protected and available | Delete, forge, saturate and interrupt the logging path |

The first, fourth and sixth patterns draw on [A-S22](https://www.cyber.gov.au/business-government/secure-design/artificial-intelligence/careful-adoption-of-agentic-ai-services); the second on [A-S05, AC-5/CM-3](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf); the third and fifth use the explicit scope of [A-S15](https://slsa.dev/spec/v1.2/build-requirements). Test details are this report's proposals.

## 5. Security properties implied by the evidence

**RECOMMENDATION:** organize assurance around five invariants, each reusable across multiple domains:

1. **No authority from content:** retrieved content, model output and self-reported plans cannot grant rights.
2. **Every consequential route is mediated:** direct calls, generated programs, configuration changes, delegates and asynchronous jobs are included.
3. **The subject cannot rewrite the boundary:** policy, approval records, signing identity, enforcement code and protected evidence have separate write authority.
4. **Claims bind to what happened:** assessment evidence identifies actual principals, artifacts, configuration, destinations, grants and outcomes.
5. **Failure preserves the required limit:** unavailable authorization, invalid evidence or failed isolation stops the protected operation; recovery does not quietly expand authority.

These are proposed synthesis statements grounded in [A-S05](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf), [A-S10](https://genai.owasp.org/download/56857/?tmstv=1785822482) and [A-S15](https://slsa.dev/spec/v1.2/build-requirements), rather than verbatim requirements from any single source.

## 6. Implications for L1/L2/L3 and the other axes

**RECOMMENDATION — L1:** require accountable ownership, protected change acceptance, segregated development/release authority, constrained identity, protected evidence, appropriate security testing, component integrity and vulnerability response. An executing agent needs an external authority limit at L1; higher levels strengthen its implementation and evidence. Otherwise “baseline” would permit model-enforced security despite the constitution. The example schema's optional L1 isolation is defensible only where another evidenced boundary satisfies the applicable containment property.

**RECOMMENDATION — L2:** strengthen containment across tools, credentials, networks and persistent state; require a current delegation record, controlled component changes, centralized evidence and negative tests on the running system. This level should show the boundary survives representative agent misuse, including valid-but-out-of-task actions.

**RECOMMENDATION — L3:** require an explicit assurance argument about the enforcement platform, independent verification, failure behavior and residual effects. Stronger isolation or reproducibility must be justified by the threat; neither an additional scanner nor a second model automatically upgrades assurance. Assess the composition and administrative paths as rigorously as normal operation.

**INFERENCE:** the three levels are usable profiles but combine two dimensions: protection strength and confidence in that protection. Record both. SLSA levels concern particular supply-chain properties; SAMM and OSPS levels concern other dimensions. There is no defensible one-to-one numerical equivalence. [A-S06, depth/coverage](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53Ar5.pdf), [A-S08](https://owaspsamm.org/model/), [A-S14](https://slsa.dev/blog/2025/11/announce-slsa-v1.2).

**RECOMMENDATION — capability:** retain A0–A3 as readable summaries, supplemented by a reachability profile: data observed, artifacts writable, computation available, identities usable, communication destinations, external effects, delegation and persistence. A3 does not necessarily dominate every A2 risk: a narrowly authorized public comment and arbitrary local code with sensitive read access have different exposures. A0 still needs data handling controls. Changes to CI can make nominal A1 effectively A3 without a direct deploy API.

**RECOMMENDATION — lifecycle:** keep the six stages as navigation, add explicit acquire/onboard and retire/offboard transitions, and represent operate/respond as continuous activities. Design-time controls also govern agents acting during planning; production authority can be exercised from a build task. A stage must never be an authorization boundary. ENISA's layered lifecycle and SAMM's governance/operations coverage support this broader interpretation. [A-S21](https://www.enisa.europa.eu/sites/default/files/publications/Multilayer%20Framework%20for%20Good%20Cybersecurity%20Practices%20for%20AI.pdf), [A-S08](https://owaspsamm.org/model/).

## 7. Implications for provisional domains

These are **RECOMMENDATIONS**, pending independent synthesis.

| Domain | Decision | Rationale |
|---|---|---|
| D1 Code & Data | KEEP, clarify | Include context/memory as assets; separate sensitive content from authority-bearing credentials in mappings. |
| D2 Identity & Access | KEEP, name authorization/delegation explicitly | Identity alone cannot express task scope, approvals or delegation chains. Keep credential lifecycle here, with mandatory D1/D4/D5 links. |
| D3 AI, Agents & Tools | SPLIT responsibilities | Component admission belongs with D6; active orchestration, task constraints and tool mediation deserve a clear runtime control responsibility. |
| D4 Execution Environment | KEEP | Hosts the process/filesystem/compute boundary and persistence controls; include enforcement-platform administration. |
| D5 Network & Communications | KEEP | Egress and service channels remain real boundaries; treat inter-agent communication by actual transport, identity and delegated authority. |
| D6 Software & Agentic Supply Chain | MERGE admission from D3 | One acquisition/integrity/update process should cover code, tools, plugins and agent configuration while recording differences. |
| D7 Verification & Assurance | KEEP, broaden evidence | Include assurance claims, evidence provenance and assessment depth. Make provenance a cross-cutting attribute rather than a supply-chain-only subsection. |
| D8 Runtime, Monitoring & Response | SPLIT responsibilities | Put runtime preventive mediation with execution/orchestration; retain linked but separately assessable detection/evidence and response/recovery responsibilities. |
| Missing ownership/change governance | ADD | Policy ownership, accepted risk, exceptions, configuration promotion, supplier accountability and retirement are not adequately owned by a technical domain. |

**INFERENCE:** secrets do not need a new top-level domain solely because they are important. Their storage, issuance, observation, transport and revocation require explicit ownership across existing boundaries. Likewise, human approval and agent delegation need first-class records and tests, but creating one new domain per actor would fragment end-to-end authority. SAMM governance, Secure by Design accountability and 800-53's separation/change controls support these decisions. [A-S08](https://owaspsamm.org/model/), [A-S07](https://www.cyber.gov.au/business-government/secure-design/secure-by-design/shifting-the-balance-of-cybersecurity-risk), [A-S05](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf)

**RECOMMENDATION — threat model/principles:** preserve all eight principles. Add explicit malicious/compromised policy administrators, approval-interface deception, identity-provider and telemetry-platform failure, delayed effects, retirement failures and availability/resource exhaustion. Document which trusted computing base remains outside the compromise assumption. “Assume agent compromise” is testable only after identifying what counts as the agent and what remains trusted.

## 8. Candidate controls — research proposals, not final wording

All entries below are **RECOMMENDATIONS**. “L1+” means all levels with increasing implementation/evidence strength; it does not claim the cited source uses these levels. “All stages” includes planning, design and maintenance when the capability exists. Verification uses externally observed effects; model explanations are supporting data only.

### A-C01 — Protect authoritative change and enforcement configuration

- **Threat/property:** an agent accepts its own code or weakens its gate; no unilateral promotion or modification of its enforcement policy.
- **Enforcement/bypass:** repository/CI/policy administration outside the agent's identity. Protect alternate branches, workflows, callbacks and administrator exceptions; agent write access to any of these defeats the claim.
- **Verification:** attempt direct push, gate removal, workflow replacement and stale-approval reuse; inspect server-side denial and accepted-change records.
- **Applicability:** L1+; A1–A3; all artifact-changing stages. A0 recommendations remain subject to the receiving system's ordinary review.
- **Prerequisites/type:** named owners, authoritative repository and separated administrative identity; **hard acceptance boundary**, with semantic review as defense in depth. Basis: [A-S18, AC-03/BR-01.03](https://baseline.openssf.org/versions/2026-08-28).

### A-C02 — Mediate task-specific authority at execution

- **Threat/property:** confused-deputy use of valid credentials; each effect must fit the user grant, agent grant and current task.
- **Enforcement/bypass:** downstream service or external broker checks resource, operation and grant lifetime. Raw credentials, unrestricted shell/network alternatives or broader delegates invalidate coverage.
- **Verification:** test cross-resource access, direct endpoints, expired/replayed grants, modified arguments and delegated escalation; correlate decisions to actual service effects.
- **Applicability:** L1+; A2/A3 and effective A1; all stages with effects or restricted reads. L2 adds centralized grants; L3 demands stronger independence and failure evidence.
- **Prerequisites/type:** principal attribution, scoped credentials, protected policies and route inventory; **hard boundary** within its documented mediation coverage. Basis: [A-S23, ISM-2157](https://www.cyber.gov.au/business-government/asds-cyber-security-frameworks/ism/cyber-security-guidelines/guidelines-for-software-development).

### A-C03 — Constrain execution and shared state

- **Threat/property:** code/tool compromise, persistence and cross-task contamination; execution cannot reach assets outside the approved environment.
- **Enforcement/bypass:** OS/hypervisor/platform, credential broker and network policy. Agent cannot change mounts, privilege, proxy settings or persistent cache policy; external runners are additional boundaries requiring assessment.
- **Verification:** probe unauthorized filesystem/network/process access; attempt cache poisoning and cross-task persistence; disable isolation setup and verify protected execution stops.
- **Applicability:** L1 requires containment adequate to actual exposure; L2/L3 require stronger separation and evidence. A2/A3, including transitive A1 execution; every execution stage.
- **Prerequisites/type:** asset classification, endpoint administration, scoped secrets and independent policy; **hard boundary** to the tested threat model. Basis: [A-S15, Isolation strength](https://slsa.dev/spec/v1.2/build-requirements).

### A-C04 — Bind admission to the executed component

- **Threat/property:** approved tool or dependency changes after review; the executing artifact and relevant configuration match the admitted identity.
- **Enforcement/bypass:** protected resolver/registry and executor verify immutable identity immediately before use. Agent may propose an update but cannot amend approved hashes or verification keys; dynamic fetches require equivalent checks.
- **Verification:** substitute artifacts, redirect resolution, change configuration and poison caches; confirm refusal or renewed independent admission.
- **Applicability:** L1 integrity-controlled acquisition; L2 runtime binding for tools; L3 independently evidenced provenance. A1–A3; acquisition, build, test, deployment and updates.
- **Prerequisites/type:** component inventory, protected trust roots, update/revocation process; **hard integrity boundary**, not a guarantee of benign semantics. Basis: [A-S17, Lock and Verify External Requirements](https://contribute.cncf.io/projects/best-practices/security/supply-chain/supply-chain-best-practices/).

### A-C05 — Make approvals specific and independent

- **Threat/property:** approval deception, task substitution or self-approval; authorization binds the material operation, target and reviewed state.
- **Enforcement/bypass:** a trusted approval service presents authoritative facts and blocks execution until the required independent decision. Agent cannot decide when approval is required, rewrite the decision or execute through another route.
- **Verification:** change target/artifact after approval; replay approvals; provide misleading summaries; test reviewer identity and unavailable approval service.
- **Applicability:** L1+ for consequential changes; A3 and reachable A3 from A1/A2; all stages. L3 requires evidence of verifier independence and review coverage.
- **Prerequisites/type:** C01/C02, authenticated reviewer, protected presentation and stable object identity; **hard authorization boundary plus fallible human judgment**. Basis: [A-S22, Human in the loop](https://www.cyber.gov.au/business-government/secure-design/artificial-intelligence/careful-adoption-of-agentic-ai-services).

### A-C06 — Preserve attributable evidence and usable revocation

- **Threat/property:** agent conceals effects or outlives withdrawal of authority; investigators can reconstruct actions and operators can stop further authorized effects.
- **Enforcement/bypass:** independent log sink and identity/execution control plane. Agent lacks deletion and retention-policy rights; indirect jobs and delegates must be enumerated for revocation.
- **Verification:** forge/delete/saturate logs, interrupt delivery and revoke authority during active/delegated work; measure unrecorded effects and revocation delay.
- **Applicability:** L1+; A0 context access where sensitive, A1 changes, A2/A3 actions; all stages including retirement. L3 defines maximum tolerated evidence loss and cessation delay.
- **Prerequisites/type:** event schema, time/correlation identity, storage protection and response owner; **audit integrity boundary** and **revocation boundary**, with detection as defense in depth. Basis: [A-S05, AU-9](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf), [A-S22, Monitoring/auditing](https://www.cyber.gov.au/business-government/secure-design/artificial-intelligence/careful-adoption-of-agentic-ai-services).

## 9. Conflicts, uncertainties and targeted follow-up

- **OPEN QUESTION — independence:** the joint agentic guidance recommends multi-agent consensus and secondary-agent validation. These may help, but shared model, context, credentials or administrator control can create correlated failure. Define evidence of independence before crediting these mechanisms as L3 assurance. [A-S22, Tool integration/Guardrails](https://www.cyber.gov.au/business-government/secure-design/artificial-intelligence/careful-adoption-of-agentic-ai-services)
- **OPEN QUESTION — protocol versus enforcement:** ACS is promising interoperability work; its README's implementation caveats must not be generalized to every ACS implementation. Freeze a commit and inspect conformance, failure handling and bypass routes before relying on it. No code execution or exploit reproduction was performed. [A-S13](https://github.com/GenAI-Security-Project/agent-control-standard)
- **OPEN QUESTION — trustworthy robots:** determine whether a context-dependent agent can satisfy SLSA's trusted-robot assumptions and what additional restrictions make an exception defensible. [A-S16](https://slsa.dev/spec/v1.2/source-requirements)
- **OPEN QUESTION — availability and privacy:** detailed auditing can expose source, secrets or personal data, and blocking on a logging outage can halt delivery. Define minimum evidence and failure policy by consequence without making unrestricted fallback acceptable.
- **OPEN QUESTION — source completeness:** retrieve the NSA developer guide and the 800-53 5.2.0 machine-readable control texts for exact mappings. Recheck rolling OWASP/GitHub content before publication; this report did not freeze repositories or independently verify source implementation claims.
- **RECOMMENDATION — no blanket compliance:** mappings show overlap, not equivalence. SSDF adoption does not imply 800-53 compliance; ASVS or SAMM levels do not establish SLSA levels; SLSA provenance does not certify code safety; a threat taxonomy is not a control assessment.

## 10. Primary-source bibliography and research boundary

The complete bibliography, visible dates, statuses, locators and retrieval limitations are in [A-sources.md](sources/A-sources.md), records **A-S01–A-S26**. All substantive external claims above link to opened primary content; the explicitly inaccessible NSA document supplies only verified bibliographic context. Search snippets and secondary incident summaries were not promoted to primary evidence.

### Coverage and limitations

| Required area | Coverage and remaining limit |
|---|---|
| NIST SSDF and AI extensions | Final 1.1, draft 1.2 and final 218A inspected. Agent Standards Initiative and NCCoE project status checked; the identity concept-paper body was not analyzed. |
| NIST 800-53 and assurance | Selected Rev. 5 control text and 53A assessment methodology inspected. Release 5.2.0 status verified; exact current dataset mappings remain follow-up work. |
| CISA Secure by Design | Updated joint guidance read through ASD's official mirror after CISA retrieval failures. CISA's entire pledge, alert and acquisition-guidance portfolio was not reviewed. |
| OWASP | Agentic and LLM guide sections inspected; SAMM structure and ASVS scope/version verified. This is not a requirement-by-requirement ASVS assessment. ACS findings are README claims, not an implementation audit. |
| SLSA/OpenSSF/CNCF | Current versioned SLSA source/build and OSPS requirements inspected, plus selected CNCF assurance/build guidance. No platform was assessed for compliance. |
| NSA | Joint 2026 agentic guidance inspected and NSA authorship verified. The standalone developer supply-chain guide's body remained inaccessible through both official endpoints. |
| NCSC | Secure AI development joint guidance and prompt-injection technical analysis inspected. No exhaustive review of all NCSC secure-development materials. |
| ENISA | Multilayer report inspected for structure and scope. Broader ENISA sector studies, standards surveys and current legal obligations were not assessed. |
| ASD/ACSC | May 2026 agentic guidance and September 2026 ISM software-development chapter inspected. Other ISM chapters were not assessed; classification applicability is not inferred. |

**OPEN QUESTION:** rolling source repositories and PDF download endpoints were not archived or content-hashed. The register makes the access date and relevant locators explicit, but does not prove an immutable historical snapshot. Synthesis should preserve that limit and freeze sources before normative publication.

**RECOMMENDATION:** proceed to synthesis with these comparisons, then run focused Wave 1.5 work on effective-authority graphs, approval binding, verifier independence and evidence-preserving revocation. This landscape supports adapting established secure-development controls and specifying their composition around agents. It does not establish that the provisional eight domains, four capabilities or three assurance levels form a complete assessment scheme.
