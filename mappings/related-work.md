# Related work — reconciled Wave 1 evidence map

**Status:** research mapping, not adopted controls, product certification or the Wave 1 synthesis. **Evidence cutoff:** 2026-09-26 UTC. This comparison integrates the completed independent workstreams [A](../research/notes/wave1/A-existing-frameworks.md), [B](../research/notes/wave1/B-frontier-practices.md), [C](../research/notes/wave1/C-incidents-failures.md), [D](../research/notes/wave1/D-secure-sdlc-baseline.md) and [E](../research/notes/wave1/E-high-assurance.md), the completed [reconciliation](../research/notes/wave1/EVIDENCE-RECONCILIATION.md), and [F2](../research/notes/wave1/F2-post-reconciliation-red-team.md). The current [synthesis](../research/notes/wave1/SYNTHESIS.md) owns structural decisions; this map supplies bounded source relationships.

**FACT** reports inspected source content, including attributed vendor descriptions. It does not imply independent implementation testing. **INFERENCE** identifies applicability or an assessment gap. **RECOMMENDATION** proposes how to reuse or map prior work. **OPEN QUESTION** identifies missing evidence.

Source IDs retain their workstream prefixes. Full metadata, dates, versions, section/page locators and retrieval limits are in the [A](../research/notes/wave1/sources/A-sources.md), [B](../research/notes/wave1/sources/B-sources.md), [C](../research/notes/wave1/sources/C-sources.md), [D](../research/notes/wave1/sources/D-sources.md) and [E](../research/notes/wave1/sources/E-sources.md) source registers. The added [RI](../research/notes/wave1/reconciliation/RI-sources.md), [RL](../research/notes/wave1/reconciliation/RL-sources.md) and [RP](../research/notes/wave1/reconciliation/RP-sources.md) fragments preserve primary verification and limits. The combined 169 records include repeated source families. Direct links below point to the primary sources. Rolling documents were generally not archived or content-hashed; the access date is an observation date, not an immutable version.

## How this framework relates to prior work

**RECOMMENDATION:** use existing work for its established purpose, then state the additional property or evidence needed when agents participate in development. The relevant objects differ:

| Object being assessed | Related work to reuse | Additional mapping question |
|---|---|---|
| Development organization and process | SSDF, SAMM, Secure by Design | Who owns agent policy, exceptions and consequential acceptance? |
| Product and service security | ASVS, LLM/agentic guidance, government AI guidance | Which requirements secure the development platform itself? |
| Source and artifact integrity | SLSA, OpenSSF, CNCF, Sigstore | What was accepted, built, verified and actually executed? |
| Agent execution and tools | Platform sandbox, policy and credential documentation | Does the deployed boundary cover every reachable action path? |
| Assurance and recovery | NIST systems engineering, assessment and response guidance; NASA IV&V | What claim is supported, under which assumptions, with what independence and failure behavior? |

These are complementary scopes. A guide's omission is not evidence that a deployed product lacks a control. A documented feature demonstrates a possible mechanism, not universal enforcement or a framework assurance level. None of the mappings below establishes original novelty or superiority.

### LKDV continuity and conventional foundations

**FACT / RECOMMENDATION:** the three LKDV essays establish prior reasoning about compromise impact, runtime secret exposure, defensive tooling and CI trust. They supply lineage, not independent validation. Inherit those questions and the fundamentals-first emphasis; use independently sourced Wave 1 properties for scoped L1. Supersede universal claims that pinning or moving package-age delays establish reproducibility, that prevention is impossible, or that a particular identity/monitoring mechanism is mandatory everywhere. The AI Dev Toolkit is adjacent workflow education; only the exact homepage and relevant foundation page were inspected. [RL-S01–04/09 and detailed inherit/supersede decisions](../research/notes/wave1/reconciliation/L-prior-related.md#what-should-sasdlc-inherit-or-supersede-from-lkdv).

## 1. Anthropic — The AI-native SDLC playbook

**FACT — Correct artifact and scope:** the supplied share link resolves to the official fourteen-lesson [Academy course, RL-S05](https://academy.claude.com/courses/ai-native-sdlc-playbook/introduction), whose available text/code/tables/captions were fully read. It is distinct from Louis Claxton's [August 21 blog, RL-S06/B-S01](https://claude.com/blog/the-ai-native-sdlc-playbook). Both describe six non-linear stages, artifact handoffs, skills, review/evals, deployment and operations with substantive security/governance. The course has no verified publication date or immutable edition; do not transfer the blog date or dedicated recurring-scan subsection to it.

**FACT — Managed gates:** the course explicitly says that `allowManagedHooksOnly` excludes the standalone project hook and requires the gate in the managed file's own `hooks` block. Credit that clarification. [RL-S05 lesson 11](https://academy.claude.com/courses/ai-native-sdlc-playbook/hooks-as-approval-gates).

**RECOMMENDATION — Reuse and difference:** reference accepted intent/specification/plan relationships, protected tests, scoped CI, review feedback and maintenance intake, preserving existing systems of record. SASDLC proposes assessment of coverage, external enforcement, trust assumptions and evidence across implementations. Reject an exclusive “Anthropic supplies workflow; SASDLC supplies security” distinction and any unsupported originality/superiority claim.

**INFERENCE — Assessment limits:** the illustrative hook's command substrings and nonempty approval variable do not themselves bind resolved effect, artifact, target or expiry. Correct installation does not prove protection of the hook/interpreter or alternate-route coverage. Fresh verifier context can aid judgment but does not establish independent authority/evidence for each material predicate. These are analysis of examples, not reproduced product vulnerabilities. Conventional identity, source acceptance, CI isolation, release admission and recovery remain implementation prerequisites.

**Evidence limit:** all course lessons and the separate blog's substantive text were inspected; image pixels and every linked reference were not. No product binary or customer deployment was audited. See the [full comparison](../research/notes/wave1/EVIDENCE-RECONCILIATION.md#anthropic-ai-native-sdlc-comparison); uninspected PDFs/whitepapers add no support.

## 2. NIST — secure development, controls and assurance

### SSDF 1.1, draft 1.2 and the AI community profile

| Source and status | FACT: scope/overlap and reusable concepts | INFERENCE: difference or gap | RECOMMENDATION: mapping strategy |
|---|---|---|---|
| [A-S01 / D-S01 — SP 800-218, SSDF 1.1](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-218.pdf), final, 2022-02-03 | Outcome-oriented secure-development practices: organizational preparation, protected software/environments, secure production and vulnerability response. PO.3/4/5 and PS/PW/RV remain relevant when developers use agents. | Risk-based adoption and notional examples do not define this framework's exact baseline or prove runtime containment. | Reuse practice/task IDs for conventional foundations. Identify local implementation, evidence and any additional agent-specific constraint separately. |
| [A-S02 — SP 800-218 Rev. 1, SSDF 1.2](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-218r1.ipd.pdf), initial public draft, 2025-12-17 | Adds continuous improvement (PO.6) and update/release practices (PS.4), including staged rollout and rollback considerations. | A proposed revision is not the final baseline. Applying it to harness/tool/policy updates requires explicit scope choices. | Maintain a marked draft delta alongside final 1.1 mappings. Recheck finalization before normative publication. |
| [A-S03 — SP 800-218A](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-218A.pdf), final, 2024-07-26 | AI-model-development community profile for model producers, AI-system producers and acquirers; includes secure toolchains and evidence. | Its principal object is developing/integrating AI models, not every case of an agent developing arbitrary software. | Map model/provider acquisition and agent-platform development requirements where applicable. Label extrapolations; its priorities are not SASDLC assurance levels. |

The [NIST publication index, A-S01/D-S02](https://csrc.nist.gov/projects/ssdf/publications) supplied the final/draft status at cutoff.

### System controls and assessment

**FACT — Scope/reuse:** SP 800-53 supplies access enforcement, information flow, separation of duties, least privilege, change control and audit-protection vocabulary. SP 800-53A distinguishes examine/interview/test and assessment depth/coverage. These apply to the development system and to evidence about its controls. [A-S05 — Rev. 5 PDF](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf), [A-S06 — 53A](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53Ar5.pdf)

**RECOMMENDATION — Mapping:** reference relevant controls and enhancements, retaining organization-defined parameters and applicability. Record an examined policy, a runtime denial test and a resilience exercise as different evidence. Do not import a full control baseline or claim compliance from a cross-reference.

**Evidence limit:** the workstreams inspected the December-2020-updated Rev. 5 PDF and selected 53A passages. [Release 5.2.0, A-S04](https://csrc.nist.gov/News/2025/nist-releases-revision-to-sp-800-53-controls) was verified as published 2025-08-27, but its complete machine-readable catalog was not compared. Exact current mappings require that follow-up.

### Verification, response and emerging agent standards

- **FACT / RECOMMENDATION:** [NIST IR 8397, D-S13](https://nvlpubs.nist.gov/nistpubs/ir/2021/NIST.IR.8397.pdf), final October 2021, supplies a developer-testing portfolio. Map its techniques and scope; do not treat its recommended coverage percentage as proof that authorization or policy failures were tested. Pipeline/configuration verification needs explicit treatment beyond its stated executable-software scope.
- **FACT / RECOMMENDATION:** [SP 800-61 Rev. 3, D-S14](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-61r3.pdf), final April 2025, supplies response/evidence/recovery concepts. Apply them to development identities, releases and persistent state; agent-token revocation details remain an implementation profile.
- **FACT / OPEN QUESTION:** the [AI Agent Standards Initiative, A-S25](https://www.nist.gov/news-events/news/2026/02/announcing-ai-agent-standards-initiative-interoperable-and-secure), announced 2026-02-17, and [NCCoE identity/authorization project, A-S26](https://www.nccoe.nist.gov/projects/software-and-ai-agent-identity-and-authorization) are relevant emerging work. The latter displayed “Reviewing Comments”; only project status/scope, not the concept-paper body, was inspected. Do not map it as a final standard.

**FACT / RECOMMENDATION — added government sources:** [NIST IR 8587, RP-S24](https://csrc.nist.gov/pubs/ir/8587/final), final September 15, addresses token/assertion verification, scope/lifetime, revocation and monitoring; it is not a complete agent-task authorization standard. The [NIST-hosted GSA presentation, RP-S22](https://csrc.nist.gov/Presentations/2026/security-considerations-for-multi-agent-ai-sys-1) contains contributor recommendations on signing, capability attestation, sequence authorization and shared state. Its related preprint and workshop hosting do not establish a finalized NIST MAS standard or binding GSA policy. Preserve NCCoE's consultation status and source lineage.

## 3. OWASP — program maturity, verification and agent risks

| Source/status | FACT: scope and reusable concepts | INFERENCE / RECOMMENDATION: differences and mapping |
|---|---|---|
| [SAMM v2, A-S08](https://owaspsamm.org/model/); rolling model page | Five business functions and fifteen practices cover governance through operations. | Reuse organizational ownership and improvement practices. SAMM maturity measures a different object from execution containment; no numeric level equivalence. |
| [ASVS 5.0.0, A-S09](https://github.com/OWASP/ASVS); stable May 2025 | Verification standard for web applications/services. | Apply relevant requirements to tool endpoints, brokers, control planes and review UIs. It does not cover every software type or establish whole-workflow assurance. Only scope/version were verified in A; detailed requirement mapping remains work. |
| [LLM Top 10 2026, A-S10](https://genai.owasp.org/resource/owasp-genai-llm-top-10-2026/); published August 2026 | Threat/mitigation guide; LLM03:2026 addresses excessive agency and complete mediation in authorization logic. | Reuse risk vocabulary and distinguish reducing injection likelihood from limiting effects. Record edition plus ID because numbering changed. A Top 10 is not an exhaustive assessment standard. |
| [Agentic Top 10 2026, A-S11](https://genai.owasp.org/download/52117/); published 2025-12-09 | Covers tool misuse, privilege, supply chain, memory/context, inter-agent communication, cascading failure and human-agent trust. | Map threats to concrete development boundaries and tests. Do not treat the incident appendix as independently verified or infer prevalence from the list. |
| [Agent Control Standard, A-S12](https://genai.owasp.org/resource/agent-control-standard-acs/); September 2026 resource announcement | Runtime hook/policy interoperability project. | Investigate as an implementation option, separately from risk taxonomies. Its [reference README, A-S13](https://github.com/GenAI-Security-Project/agent-control-standard) documents failure/authentication caveats; these are implementation-owner claims, not an audit or a finding about every ACS implementation. Freeze a revision before reliance. |
| [Secrets Management Cheat Sheet, D-S09](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html); rolling guidance | Secret access, distribution, auditing, lifecycle and CI/CD handling. | Reuse established secret-management practices, then assess brokered operations and delegated authority. Hiding a secret does not by itself restrict what an authenticated tool can do. |

**RECOMMENDATION:** keep separate mapping relations for a threat taxonomy, an organizational practice, a verification requirement and a runtime mechanism. Sharing the OWASP name does not make these interchangeable types of evidence.

## 4. SLSA, OpenSSF and CNCF — software supply-chain assurance

### SLSA 1.2

**FACT — Scope/reuse:** SLSA 1.2, released 2025-11-24, has distinct build and source tracks. Build requirements address provenance and build-platform isolation; consumer verification compares an artifact and provenance against trusted expectations. The source track addresses revision history, enforced technical controls and review. [A-S14 — release](https://slsa.dev/blog/2025/11/announce-slsa-v1.2), [A-S15/E-S03 — build](https://slsa.dev/spec/v1.2/build-requirements), [D-S04/E-S04 — verification](https://slsa.dev/spec/v1.2/verifying-artifacts), [A-S16/D-S05 — source](https://slsa.dev/spec/v1.2/source-requirements)

**FACT — Limits:** Build L3 does not require hermeticity or prevent an intentionally unsafe build; dependency completeness remains best effort. Source two-party review has defined combinations and trusted-robot exceptions. **INFERENCE:** an agent whose behavior depends on hostile context needs an explicit argument before inheriting an automation exception.

**RECOMMENDATION — Mapping:** retain track, version, requirement and verified property. Extend coverage to agent-influenced instructions/configuration and downstream execution only where an implementation actually verifies them. Keep provenance, source review, agent containment and semantic correctness as separate claims. SLSA Build L3 is not SASDLC L3.

### OpenSSF OSPS Baseline

**FACT — Scope/reuse:** [OSPS v2026.08.28, A-S18](https://baseline.openssf.org/versions/2026-08-28) was marked current. It provides maturity-dependent project-security criteria, including primary-branch protection and protection of privileged CI assets from untrusted code.

**RECOMMENDATION — Mapping:** reuse individual criteria and existing relations to SSDF/SLSA. Explain exceptions when applying open-source criteria to private development; public-repository requirements do not transfer. Its maturity thresholds do not define this framework's assurance thresholds. No project conformance assessment was performed.

### CNCF supply-chain practices

**FACT — Scope/reuse:** [CNCF Software Supply Chain Best Practices, A-S17](https://contribute.cncf.io/projects/best-practices/security/supply-chain/supply-chain-best-practices/) distinguishes assurance needs and risk environments, uses moderate assurance as its baseline, and describes controlled inputs and reproducible builds. Original v1.0 dates to May 2021; the migrated HTML is rolling guidance.

**RECOMMENDATION — Mapping:** reuse threat-based pipeline composition and input-verification practices. Identify which recommendations assume containers or cloud-native infrastructure. Do not infer a secure pipeline from tool selection or copy an assurance category without its context.

## 5. CISA and government secure-development guidance

### CISA Secure by Design

**FACT — Scope/reuse:** [Shifting the Balance of Cybersecurity Risk, A-S07](https://www.cyber.gov.au/business-government/secure-design/secure-by-design/shifting-the-balance-of-cybersecurity-risk) addresses manufacturer responsibility, customer outcomes, transparency/accountability and leadership. The official ASD mirror records April 2023 publication and October 2023 update.

**RECOMMENDATION — Mapping:** use its principles for ownership, secure defaults, supplier expectations and exception accountability in agent platforms. **INFERENCE:** organizational commitment needs technical evidence at each protected operation. This guidance is not an execution protocol. CISA endpoints were inaccessible; the inspected co-author mirror supplies the substantive evidence.

### NCSC/CISA secure AI development and NCSC prompt-injection analysis

**FACT — Scope/reuse:** the joint [secure AI system development guidelines, A-S19](https://www.cyber.gov.au/business-government/secure-design/artificial-intelligence/guidelines-for-secure-ai-system-development), published November 2023, cover design, development, deployment and operation/maintenance, including supply-chain and prompt/model/data documentation. NCSC's [December 2025 technical analysis, A-S20](https://www.ncsc.gov.uk/blog-post/prompt-injection-is-not-sql-injection) advocates deterministic limits on effects and managing residual injection risk.

**RECOMMENDATION — Mapping:** use lifecycle and acquisition concepts for development agents, then specify the development assets and authorities protected. Treat the technical blog as expert analysis, not a mathematical impossibility result. The verified corpus is selective; absence from these pages does not establish absence from all NCSC work.

**FACT / RECOMMENDATION — consequence-sensitive oversight:** the [NCSC spectrum, RP-S25](https://www.ncsc.gov.uk/blogs/the-vibe-coding-spectrum-approach-to-ai-assisted-software-development), June 18, supports oversight proportional to data/function consequences. It does not validate A0–A3, a universal autonomy matrix, or the independence of another AI reviewer.

### ASD/ACSC and joint agentic guidance, including NSA

**FACT — Scope/reuse:** [Careful adoption of agentic AI services, A-S22](https://www.cyber.gov.au/business-government/secure-design/artificial-intelligence/careful-adoption-of-agentic-ai-services), dated 2026-05-01, is co-authored by ASD/ACSC, CISA, NSA and Canadian/New Zealand/UK agencies. It discusses identity, oversight, isolation, runtime authorization and auditing, alongside prompt and multi-agent techniques. The [September 2026 ISM development chapter, A-S23](https://www.cyber.gov.au/business-government/asds-cyber-security-frameworks/ism/cyber-security-guidelines/guidelines-for-software-development) includes task-scoped tool authority, continued distrust of retrieved content and agent-action logging.

**RECOMMENDATION — Mapping:** use named sections and ISM control IDs, retaining revision dates and classification applicability. Assess deterministic boundaries separately from prompt guidance or agent consensus. Do not import every classification requirement into a vendor-neutral baseline or infer that multiple agents provide independent authorization. RP-S26 rechecked the September 3 chapter and ISM-2154–2159/2030 revision details; this is the same source lineage, not independent replication, and NC/OS/P/S/TS codes do not map to SASDLC levels.

**Evidence limits:** the [NSA developer supply-chain guide catalog, A-S24](https://www.nsa.gov/Press-Room/Digital-Media-Center/Document-Gallery/igphoto/2003068942/) and [NSA/CISA CI/CD announcement, D-S16](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/3441780/nsa-and-cisa-best-practices-to-secure-cloud-continuous-integrationcontinuous-de/) establish existence/scope, but their linked report bodies could not be retrieved. They remain research leads, not detailed control evidence. NSA coverage also includes its verified co-authorship of A-S22.

### ENISA

**FACT — Scope/reuse:** [Multilayer Framework for Good Cybersecurity Practices for AI, A-S21](https://www.enisa.europa.eu/publications/multilayer-framework-for-good-cybersecurity-practices-for-ai), published 2023-06-07, separates cybersecurity foundations, AI-specific practices and sector-specific practices.

**RECOMMENDATION — Mapping:** preserve that dependency structure: identify conventional prerequisites before adding agent-specific controls and consequence-specific profiles. **INFERENCE:** the report's AI-system object differs from the complete software-development process. No EU legal obligation or sector certification is established by this comparison; broader ENISA studies were not exhaustively reviewed.

## 6. Frontier and platform security architectures

The following entries map documented mechanisms and their deployment conditions. They do not rank vendors. Product families, client versions, cloud/local modes and configuration ownership must remain explicit.

### Anthropic security engineering and Claude Code

**FACT — Scope/reuse:** the [July 2026 AI-native SDLC account, B-S06](https://claude.com/blog/how-anthropic-secures-its-ai-native-software-development-lifecycle) describes conventional scanning, risk-tiered review, human accountability and invariant tests. [Containment engineering, B-S03](https://www.anthropic.com/engineering/how-we-contain-claude), dated May 2026, separates model defenses from environmental restrictions and reports an allowed-domain exfiltration issue repaired with session-aware proxy checks. [Claude Code sandbox documentation, B-S04](https://code.claude.com/docs/en/sandboxing) records specific filesystem, network, socket and excluded-command limitations.

**RECOMMENDATION — Mapping:** use these as implementation examples for OS containment, independent policy custody and recipient-aware egress. Inspect [settings precedence, B-S05](https://code.claude.com/docs/en/settings) for the deployed release and each setting. **INFERENCE:** a managed setting or protected hostname does not alone establish coverage of all execution paths or destination accounts.

**Limits:** rolling docs include multiple 2.1.x behavior changes. The organizational account and containment retrospective are first-party descriptions; neither was independently audited. Local MCP services outside a VM must be assessed in their own execution context.

### OpenAI — Codex and Agents API

**FACT — Scope/reuse:** [approval/security documentation, B-S07](https://learn.chatgpt.com/docs/agent-approvals-security) distinguishes approval from sandbox enforcement and identifies traffic outside the command proxy. [Sandbox documentation, B-S08](https://learn.chatgpt.com/docs/sandboxing) describes child-command restrictions. [Cloud internet settings, B-S09](https://learn.chatgpt.com/docs/cloud/internet-access) distinguish setup from agent execution. [Agents API security, B-S11](https://developers.openai.com/api/docs/guides/agents-api/environments/security) describes restricted executor credentials and brokering third-party access.

**RECOMMENDATION — Mapping:** assess local commands, browsers, connectors, MCP, setup and cloud execution separately. Map brokered credentials to both secret custody and permitted operations. Record actual [managed requirements, B-S10](https://learn.chatgpt.com/docs/enterprise/managed-configuration), client version, authentication mode and policy-load behavior. Some profile controls require 0.138.0+; defaults and mandatory requirements differ.

**INFERENCE / limits:** a command proxy does not establish whole-session confinement, and an allowed HTTP method does not prove confidentiality. The pages are rolling and product-specific; no tenant or binary was tested. Uninspected OpenAI whitepapers supply no additional claims.

### Google — Gemini CLI and build engineering

**FACT — Scope/reuse:** [Gemini CLI sandboxing, B-S14](https://geminicli.com/docs/cli/sandbox/), updated 2026-07-17, documents backend differences and a permissive macOS default. [Policy engine guidance, B-S15](https://geminicli.com/docs/reference/policy-engine/), updated 2026-04-30, describes administrative policy, loading requirements and workspace-policy limitations.

**RECOMMENDATION — Mapping:** reuse the separation between tool-policy decisions and OS containment, with tests for deployed backend, policy ownership, expansion and failure. **INFERENCE / limits:** the sandbox flag alone does not specify confidentiality. Conflicting numerical policy-tier examples in the inspected page must be resolved through release-specific tests, not silently normalized.

Google-hosted [Bazel 7.2.0 hermeticity documentation, E-S06](https://bazel.googlesource.com/bazel/%2B/e93ea272d303248862ce5682863df05d9ee4ae36/docs/versions/7.2.0/basics/hermeticity.mdx) separately supplies controlled-input/host-independence concepts. The source is pinned, but this is not a claim about current Bazel versions or that adopting Bazel proves a build is hermetic.

**FACT / RECOMMENDATION — Google scanning:** [RL-S08](https://cloud.google.com/blog/topics/systems/using-ai-agents-to-secure-google-infrastructure/) adds an internal infrastructure-scanning/triage account with localized threat models, separated contexts and human-reviewed fixes. Reported precision and scale are attributed operational claims, not recall, independent efficacy or proof of acceptance independence. The article does not establish its complete SAST/SCA/secret-gate portfolio.

### Microsoft — Agent Framework, FIDES and shared responsibility

**FACT — Scope/reuse:** [Agent Safety, B-S16](https://learn.microsoft.com/en-us/agent-framework/concepts/agents/safety), updated 2026-08-25, makes application developers responsible for validation and notes that supplied tools run without approval by default. [Shared responsibility, B-S17](https://learn.microsoft.com/en-us/azure/security/fundamentals/shared-responsibility-ai-agent), updated 2026-08-26, separates provider/customer duties. [FIDES, B-S18](https://learn.microsoft.com/en-us/agent-framework/agents/security), updated 2026-09-16, describes experimental Python middleware for integrity/confidentiality labels and tool mediation.

**RECOMMENDATION — Mapping:** record who owns tools, identities, state, orchestration and policy. Treat label propagation as a candidate information-flow mechanism whose input authority, coverage and declassification need evidence. **INFERENCE:** deterministic policy evaluation cannot establish that labels or identity inputs are authentic.

**Limits:** FIDES' paper and implementation were not audited. Agent Safety's substantive text was readable despite an authorization banner; no gated content was inferred. Shared-responsibility guidance is not a contractual assurance allocation.

**FACT / RECOMMENDATION — mediation and DLP:** [RP-S18](https://www.microsoft.com/en-us/security/blog/2026/09/04/secure-edge-ai-customer-owned-environments/) describes protected deterministic mediation, with authentic inputs and route coverage still needing assessment. Network DLP's GA/OBO announcement is qualified by [September 25 technical limits, RP-S20](https://learn.microsoft.com/en-us/entra/global-secure-access/how-to-network-content-filtering): managed routing/identity prerequisites, HTTP/S coverage, 3 MB maximum and traffic allowed on oversized content/internal inspection error, plus protocol/encoding gaps. An enabled detector cannot alone establish a mandatory no-release claim; restrict unsupported routes/data or justify another boundary. No tenant behavior was tested.

### GitHub — Copilot cloud agent and CI/CD

**FACT — Scope/reuse:** [Copilot cloud-agent risks/mitigations, B-S12](https://docs.github.com/en/copilot/concepts/security-governance-and-network-settings/risks-and-mitigations) documents branch/identity restrictions, review and workflow-approval protections, some configurable. Its [firewall documentation, B-S13](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-the-firewall) identifies setup/MCP exclusions and bypass limitations. Conventional [branch protection, D-S06](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches), [Actions security, D-S07](https://docs.github.com/en/actions/reference/security/secure-use) and [OIDC, D-S08](https://docs.github.com/en/actions/concepts/security/openid-connect) supply review, runner and workload-identity patterns.

**RECOMMENDATION — Mapping:** assess agent writes through their downstream CI/release consumers. Verify administrator bypass, stale review, check-result semantics, runner state and cloud-role trust conditions. **INFERENCE / limits:** cloud-agent protections do not describe every local Copilot product; firewall coverage is bounded; short credential lifetime does not settle action scope. All are rolling documented behaviors, not tested conformance.

**FACT / RECOMMENDATION — added local/enterprise controls:** the [nine-pattern RP comparison](../research/notes/wave1/reconciliation/P-platform-government.md#1-what-do-the-nine-github-patterns-actually-establish) separates model availability from defaults, centrally managed permissions from context exclusions, and optional local sandboxing from mandatory enforcement. The sandbox release is preview/off by default; policy/session/client scope matters. Secret merge gates concern detected secrets at the head revision, not all prior disclosure. Workflow Evaluate mode only observes; announced November 2 default enforcement and October 22 future-feature policy activation were future at cutoff. Proof of presence can create a two-hour session and is not semantic approval of each effect. Account-scope and telemetry-reference inconsistencies remain unresolved. Assess actual configuration and independently observed effects, not announcements or screenshots.

### AWS — AgentCore policy and execution

**FACT — Scope/reuse:** [AgentCore Policy, B-S19](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/policy.html) documents external enforcement for gateway traffic. [Cedar semantics, B-S21](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/policy-understanding-cedar.html) include default deny and forbid precedence; [IAM guidance, B-S20](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/policy-permissions.html) distinguishes runtime and policy-management roles.

**RECOMMENDATION — Mapping:** use principal/action/resource/context decisions and separated administration as implementation patterns. Check direct target routes, policy inputs, credentials and missing-policy-service behavior. **INFERENCE:** deterministic evaluation of supplied inputs does not establish complete interception or correctness of probabilistic signals used in a decision.

**Evidence limits:** rolling service docs were inspected without deployment tests. For Code Interpreter, [Unit 42's historical research, C-S13](https://unit42.paloaltonetworks.com/bypass-of-aws-sandbox-network-isolation-mode/) and [current resource documentation, C-S14](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/code-interpreter-resource-management.html) describe different publication-time wording. Preserve the demonstrated historical DNS path separately from current service behavior, which was not tested. Do not equate a metadata-service change with a DNS fix.

**FACT / RECOMMENDATION — MCP access event:** [RP-S21's worked AWS architecture](https://aws.amazon.com/blogs/machine-learning/implementing-defense-in-depth-authorization-for-mcp-tools-on-amazon-quick/) adds JWT validation and role/tool authorization with conditional gates. It demonstrates an integration pattern, not complete target/argument mediation, bypass closure or independently validated immutable logging. Constrain every actual invocation route and distinguish authentication from operation authorization.

### Tenable — component review and admission

**FACT / RECOMMENDATION:** [RL-S07](https://www.tenable.com/blog/ai-agent-security-openai-tenable-cyberagents-exchange-inspector) describes commit-bound review of source/instructions, permissions, dependencies/install hooks, hidden content, egress and isolated behavior, with re-review on material change. Rollout remains unconfirmed. Reuse the review dimensions, then separately verify loaded identity and runtime authority; admission to analysis never grants scanner management privilege.

## 7. High-assurance concepts worth mapping separately

| Source/status | FACT: reusable scope/concept | RECOMMENDATION: mapping and limit |
|---|---|---|
| [NIST SP 800-160 Vol. 1 Rev. 1, E-S01](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-160v1r1.pdf), final November 2022 | Assurance cases and assessable, always-invoked, tamper-resistant protection mechanisms. | Use claim/argument/evidence/assumption structure for consequential agent boundaries. It supplies engineering criteria, not certification of a deployment. |
| [SP 800-160 Vol. 2 Rev. 1, E-S02](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-160v2r1.pdf), final December 2021 | Resilience and tradeoffs between non-persistence, monitoring and recovery. | Map compromised/outage behavior and evidence retention. Do not mandate destruction before preserving necessary evidence. |
| [SP 800-207A, E-S07](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-207A.pdf), final September 2023 | Independent enforcement plus workload identity and network policy. | Map identity and network controls together. User-origin assumptions need adaptation for unattended work; authentication and operation authorization remain distinct. |
| [SPIRE, E-S08](https://spiffe.io/docs/latest/spire-about/spire-concepts/) and [SPIFFE Workload Endpoint, E-S09](https://spiffe.io/docs/latest/spiffe-specs/spiffe_workload_endpoint/), rolling/stable specification | Workload/node attestation and out-of-band identity bootstrap. | Map identity issuance and local endpoint trust. An attested identity does not prove benign intent; “SPIRE agent” is not an AI agent. |
| [RFC 8693, E-S10](https://www.rfc-editor.org/rfc/rfc8693.html), January 2020, Proposed Standard | Delegation/impersonation distinction and scoped token exchange. | Reuse vocabulary and protocol primitives; specify grant attenuation and descendant revocation separately. Automatic revocation linkage is not guaranteed. |
| [Reproducible Builds, E-S05](https://reproducible-builds.org/docs/definition/), rolling definition; [Sigstore, E-S12](https://docs.sigstore.dev/about/threat-model/), rolling threat model | Reproduction compares specified output bytes; signatures require identity/issuer/root trust policy. | Record reproducibility, provenance and correctness as separate claims. Signing or repeatability can faithfully describe harmful inputs. |
| [NASA-STD-8739.8B, E-S13](https://standards.nasa.gov/sites/default/files/standards/NASA/B/0/NASA-STD-87398RevB.pdf), approved 2022-09-08 | Technical, managerial and financial independence; nominal and off-nominal verification. | Adapt independence dimensions to consequence and dependency structure. NASA applicability and organizational obligations do not automatically transfer to commercial teams. |

## 8. Incident evidence informs mappings; it does not rank frameworks

**RECOMMENDATION:** use the C workstream as a source of bounded verification cases. For example, [OpenAI's historical sandbox advisory, C-S01](https://github.com/openai/codex/security/advisories/GHSA-w5fx-fh39-j5rw) informs policy-root ownership; [Cline's postmortem, C-S16](https://cline.bot/blog/post-mortem-unauthorized-cline-cli-npm) informs cross-workflow state and credential revocation; [Nx's postmortem, C-S18](https://nx.dev/blog/s1ngularity-postmortem) informs release provenance enforcement. Preserve affected/fixed versions and distinguish confirmed incidents from researcher demonstrations.

**Limits:** no exploit was rerun. C's original sample does not establish prevalence or current product insecurity. [RI reconciliation](../research/notes/wave1/reconciliation/I-incidents.md) now partly closes dedicated evaluation/shared-agent coverage through Anthropic, AISI, OpenAI and METR; formal delegation/tenant guarantees and OAuth consent/audience cases remain narrower residual gaps. Preserve Anthropic's revised belief interpretation, METR's bounded independent-investigation scope, and researcher-attributed Plugin4Shell patch status. The twelve F2 cases are constructed tests, not additional incidents. Inaccessible originals and secondary version corroboration remain identified in its source register. Historical incidents cannot be used to dismiss unrelated current controls.

## 9. Rules for subsequent control mappings

**RECOMMENDATION:** every mapping should record:

1. Source ID, version/status and precise requirement or section.
2. The relationship: inherited practice, overlapping outcome, implementation example, threat evidence, or additional proposed constraint.
3. The actual asset, principal, operation and enforcement boundary.
4. Applicability and prerequisites, including policy-administration and downstream-consumer paths.
5. Evidence needed to establish implementation, plus known coverage/failure limits.

**OPEN QUESTIONS:** exact 800-53 5.2.0 mappings, inaccessible government report bodies, pinned platform behavior, approval/delegation binding, verifier independence and revocation latency remain targeted follow-up. No common numeric equivalence is established among SSDF adoption, SAMM/OSPS maturity, ASVS levels, SLSA tracks and the proposed SASDLC assurance levels. Taxonomy and baseline decisions belong to the Wave 1 synthesis; this map does not pre-empt them.
