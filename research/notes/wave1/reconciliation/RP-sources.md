# Platform and government reconciliation source register

All records belong to reconciliation workstream **P**. Accessed **2026-09-26 UTC**; cutoff **2026-09-26 UTC**. The local calendar was September 27. No post-cutoff observations are included. Unless stated otherwise, primary body text was opened through the web tool; verification means inspection of documentation, not implementation testing. Rolling pages were not frozen to commits. Dates below are publisher-visible dates, not crawler estimates. Locators use headings or printed PDF pages; PDF indexes are explicitly identified. Existing Wave 1 sources are reused explicitly rather than counted as independent new evidence.

## RP-S01 — Global model availability policy

- **Author/publisher/type:** GitHub; primary product changelog.
- **Title/URL:** [Global model policy generally available](https://github.blog/changelog/2026-08-26-global-model-policy-generally-available/).
- **Date/version/status:** 2026-08-26; GA announcement, enforcement rollout through September 1; Copilot Business/Enterprise.
- **Locators:** opening; “What's changing”; “What's next.”
- **Use/limits:** Model availability/default inheritance. No client binary version or independent rollout check. Proposed future removal of a policy state is not shipped behavior.

## RP-S02 — Default selected model

- **Author/publisher/type:** GitHub; primary product changelog.
- **Title/URL:** [Enterprise-managed settings support any default model](https://github.blog/changelog/2026-09-02-enterprise-managed-settings-support-any-default-model/).
- **Date/version/status:** 2026-09-02; GA; Business/Enterprise; Copilot app, CLI, VS Code.
- **Locators:** two substantive paragraphs.
- **Use/limits:** Defaults for new conversations and enterprise-team specialization; a preferred model is distinct from permitted model availability. No minimum client version stated.

## RP-S03 — Managed agent permissions release

- **Author/publisher/type:** GitHub; primary product changelog.
- **Title/URL:** [Enterprise managed permissions for GitHub Copilot agent operations](https://github.blog/changelog/2026-09-09-enterprise-managed-permissions-for-github-copilot-agent-operations/).
- **Date/version/status:** 2026-09-09; GA for Business/Enterprise on Copilot app, CLI, and VS Code sessions using Agent Host.
- **Locators:** three substantive paragraphs.
- **Use/limits:** Central operation policy and precedence. Does not establish support on every Copilot client, process, or tool route; no minimum version stated.

## RP-S04 — Managed settings semantics

- **Author/publisher/type:** GitHub Docs; primary technical reference.
- **Title/URL:** [Enterprise managed settings](https://docs.github.com/en/enterprise-cloud@latest/copilot/reference/enterprise-administrators/enterprise-managed-settings).
- **Date/version/status:** Rolling Enterprise Cloud `latest`; date and client release pin unavailable.
- **Locators:** `model`; `permissions` → `deny, ask, allow`; `telemetry`; `sandbox`.
- **Use/limits:** Inspected precedence, bypass and mandatory-sandbox semantics. Rendered support-table icons were absent in text extraction; use dated launch scope, not empty table cells, for client support. Telemetry subsection omits app despite RP-S12; protocol names also differ from RP-S13. Treat these as documentation inconsistencies pending release-specific verification.

## RP-S05 — Content exclusions release

- **Author/publisher/type:** GitHub; primary changelog.
- **Title/URL:** [Content exclusions generally available in Copilot app and CLI](https://github.blog/changelog/2026-09-02-content-exclusions-generally-available-in-copilot-app-and-cli/).
- **Date/version/status:** 2026-09-02; GA for Business/Enterprise app/CLI.
- **Locators:** opening two paragraphs.
- **Use/limits:** Availability statement only; RP-S06 contains important scope exclusions. No binary minimum stated.

## RP-S06 — Content-exclusion limitations

- **Author/publisher/type:** GitHub Docs; primary product documentation.
- **Title/URL:** [Content exclusion for GitHub Copilot](https://docs.github.com/en/copilot/concepts/security-governance-and-network-settings/content-exclusion).
- **Date/version/status:** Rolling; visible date/version unavailable.
- **Locators:** “Availability of content exclusion”; “Limitations of content exclusion”; “Data sent to GitHub.”
- **Use/limits:** IDE-mode, semantic-context, symlink and remote-filesystem limitations. Availability table loses graphical checkmarks in extraction, but explicit prose was readable. No empirical bypass test.

## RP-S07 — Local app sandbox release

- **Author/publisher/type:** GitHub; primary changelog.
- **Title/URL:** [Local sandboxing in the GitHub Copilot app](https://github.blog/changelog/2026-09-23-local-sandboxing-in-the-github-copilot-app/).
- **Date/version/status:** 2026-09-23; public preview, off by default.
- **Locators:** policy paragraph; “Get started.”
- **Use/limits:** Local project sessions; unsupported requested policy fails at sandboxed shell startup. Cloud/remote-host sessions excluded; app/CLI configuration separate. No minimum client version stated.

## RP-S08 — Local app sandbox mechanics

- **Author/publisher/type:** GitHub Docs; primary technical guide.
- **Title/URL:** [Configuring local sandboxing in the GitHub Copilot app](https://docs.github.com/en/copilot/how-tos/github-copilot-app/configure-local-sandboxing).
- **Date/version/status:** Rolling; public preview; app available on all plans; release pin unavailable.
- **Locators:** filesystem/network/credential subsections; “Applying policy changes”; “Running a tool outside the sandbox.”
- **Use/limits:** OS distinctions, initial permissive capabilities and bypass paths. Windows build-specific support link not inspected; no universal OS/version support inferred.

## RP-S09 — Secret merge gate

- **Author/publisher/type:** GitHub; primary changelog.
- **Title/URL:** [Block pull requests with exposed secrets from merging](https://github.blog/changelog/2026-09-09-block-pull-requests-with-exposed-secrets-from-merging/).
- **Date/version/status:** 2026-09-09; public preview; GitHub Secret Protection or Advanced Security.
- **Locators:** “What's new”; “How this rule differs from push protection”; configuration.
- **Use/limits:** Head-commit scan and alert-resolution gate, categories and bypass privileges. Detection completeness and alert-resolution legitimacy not established.

## RP-S10 — Workflow execution protection release

- **Author/publisher/type:** GitHub; primary changelog.
- **Title/URL:** [Workflow execution protections in GitHub Actions generally available](https://github.blog/changelog/2026-09-17-workflow-execution-protections-in-github-actions-generally-available/).
- **Date/version/status:** 2026-09-17; GA, following June 18 preview.
- **Locators:** opening; “What's new”; “New secure defaults.”
- **Use/limits:** Actor/event and workflow-path policies. Scheduled November 2 default enforcement is future at cutoff; evaluate mode is observational.

## RP-S11 — Workflow execution policy guide

- **Author/publisher/type:** GitHub Docs; primary technical guide.
- **Title/URL:** [Controlling who can execute GitHub Actions workflows](https://docs.github.com/en/actions/how-tos/administer/control-workflow-execution); [About Actions policies](https://docs.github.com/en/actions/concepts/about-actions-policies).
- **Date/version/status:** Rolling; dates/release pins unavailable.
- **Locators:** “Who can use”; “Preparing to add protections”; “Restrict actors”; “Evaluating policies.”
- **Use/limits:** Public repos and private Team/Enterprise repos; Evaluate is Enterprise Cloud only; built-in GitHub-feature processes exempt. No claim of GHES version availability or control of arbitrary other CI systems.

## RP-S12 — App OpenTelemetry release

- **Author/publisher/type:** GitHub; primary changelog.
- **Title/URL:** [OpenTelemetry in the GitHub Copilot app](https://github.blog/changelog/2026-09-22-opentelemetry-in-the-github-copilot-app/).
- **Date/version/status:** 2026-09-22; released feature; announcement does not explicitly label GA/preview.
- **Locators:** opening list; “Get started.”
- **Use/limits:** Managed export of agent session/model/tool traces, content disabled by default. No protected-collector completeness guarantee or minimum client version stated.

## RP-S13 — Managed OpenTelemetry release

- **Author/publisher/type:** GitHub; primary changelog.
- **Title/URL:** [Enterprise-managed OpenTelemetry export for VS Code and CLI](https://github.blog/changelog/2026-07-08-enterprise-managed-opentelemetry-export-for-vs-code-and-cli/).
- **Date/version/status:** 2026-07-08; release announcement, explicit GA/preview label absent.
- **Locators:** control list; managed precedence; exporter-header protection.
- **Use/limits:** VS Code extension and CLI Agent Host scope. Vendor says managed exporter authentication headers do not enter tool subprocess environment; independent test absent. Protocol spelling differs from RP-S04.

## RP-S14 — OpenTelemetry data and configuration

- **Author/publisher/type:** GitHub Docs; primary product guide.
- **Title/URL:** [OpenTelemetry for agent monitoring](https://docs.github.com/en/enterprise-cloud@latest/copilot/concepts/enterprise/opentelemetry).
- **Date/version/status:** Rolling; date/version unavailable.
- **Locators:** “What data does Copilot send?”; “Enabling OpenTelemetry.”
- **Use/limits:** Traces, metrics, events and content-capture default. Does not specify all fields of the pack's proposed identity→session→model→tool→target→result record or prove tamper resistance.

## RP-S15 — Future-feature default policy

- **Author/publisher/type:** GitHub; primary changelog.
- **Title/URL:** [Default Enablement of Copilot features for Copilot Business and Enterprise](https://github.blog/changelog/2026-09-24-default-enablement-of-copilot-features-for-copilot-business-and-enterprise/).
- **Date/version/status:** 2026-09-24; policy configurable at cutoff; effective date announced as 2026-10-22.
- **Locators:** opening; “What's changing.”
- **Use/limits:** Eligible GA features, preserved explicit decisions and opt-in previews. This is not evidence that future-feature blocking was already effective on September 26. Full linked eligibility matrix not inspected.

## RP-S16 — Proof-of-presence launch

- **Author/publisher/type:** GitHub; primary changelog.
- **Title/URL:** [Require proof of presence for high-impact actions](https://github.blog/changelog/2026-09-24-require-proof-of-presence-for-high-impact-actions/).
- **Date/version/status:** 2026-09-24; public preview; launch scopes EMU enterprises on github.com/GHEC-DR with Entra ID SAML/OIDC.
- **Locators:** opening; action examples; two-hour session paragraph; closing future merge statement.
- **Use/limits:** IdP reauthentication/MFA is not per-operation semantic approval. PR-merge support is announced as future. Broader account support conflicts with RP-S17's prerequisites.

## RP-S17 — Proof-of-presence configuration

- **Author/publisher/type:** GitHub Docs; primary technical guide.
- **Title/URL:** [Configuring Proof of Presence](https://docs.github.com/en/enterprise-cloud@latest/admin/configuring-settings/hardening-security-for-your-enterprise/configuring-proof-of-presence).
- **Date/version/status:** Rolling; public preview; no update date.
- **Locators:** “About”; “Supported identity providers”; “Prerequisites”; “Enabling.”
- **Use/limits:** Entra ID supported; follows sudo session model. Prerequisites link both personal-account and EMU setup, unlike launch's explicit EMU-only scope. Account expansion/date unresolved; do not silently reconcile as shipped wider availability.

## RP-S18 — Microsoft deterministic mediation

- **Author/publisher/type:** Shayak Lahiri, Principal Software Engineer in Edge Security; Microsoft Security Blog; primary architecture guidance.
- **Title/URL:** [How to secure edge AI in customer-owned environments](https://www.microsoft.com/en-us/security/blog/2026/09/04/secure-edge-ai-customer-owned-environments/).
- **Date/version/status:** 2026-09-04; authored guidance, not a product conformance specification.
- **Locators:** “Constrain model actions through deterministic mediation”; “Verify runtime before releasing sensitive assets.”
- **Use/limits:** External protected mediator; bounds and independent high-consequence decisions. Edge threat-model scope; hardware-based patterns are not universal mandates for every SDLC.

## RP-S19 — Microsoft DLP/OBO announcement

- **Author/publisher/type:** Alym Rayani, Microsoft Security marketing VP; primary product announcement.
- **Title/URL:** [What's new in Microsoft Security: September 2026](https://www.microsoft.com/en-us/security/blog/2026/09/24/whats-new-in-microsoft-security-september-2026/).
- **Date/version/status:** 2026-09-24; announcement describes network Purview/Entra integration as GA.
- **Locators:** “Protect sensitive data in motion” → “Stop sensitive data from reaching shadow AI over the network.”
- **Use/limits:** Explicitly includes OBO agent traffic. Technical applicability/failure restrictions in RP-S20 qualify the announcement; not independent efficacy evidence.

## RP-S20 — Microsoft network DLP technical limits

- **Author/publisher/type:** Microsoft Learn; primary technical documentation.
- **Title/URL:** [Create content policies for network content filtering](https://learn.microsoft.com/en-us/entra/global-secure-access/how-to-network-content-filtering).
- **Date/version/status:** Updated 2026-09-25; rolling English-US document; all inspected material within cutoff.
- **Locators:** “Prerequisites”; “Initial configuration”; “Configure a content policy”; “Known GSA network content filtering limitations”; “Known Purview DLP limitations” (retrieved lines 264–275).
- **Use/limits:** Read-only inspection; no deployed tenant test. Technical body was accessible despite generic authorization banner. English-Ireland search result retained older preview wording; not used to override newer English-US body plus dated GA announcement.

## RP-S21 — AWS MCP authorization pattern

- **Author/publisher/type:** Anneline Sibanda, David Perez Caparros, Nikhil Goyal, Josh DeMuth, Ramon Diez Lejarazu; AWS AI blog; primary worked architecture/tutorial.
- **Title/URL:** [Implementing defense-in-depth authorization for MCP tools on Amazon Quick](https://aws.amazon.com/blogs/machine-learning/implementing-defense-in-depth-authorization-for-mcp-tools-on-amazon-quick/).
- **Date/version/status:** 2026-09-17; tutorial, not protocol mandate or universal product default.
- **Locators:** introduction; “Multi-gate authorization” table; prerequisites; “Authorization interceptor”; tool Lambda paragraph; validation examples.
- **Use/limits:** Existing Gateway/Lambda/DynamoDB deployment assumed. Article describes immutable audit records; storage immutability implementation and bypass resistance not independently inspected. No client minimum or regional matrix established.

## RP-S22 — GSA multi-agent presentation hosted by NIST

- **Author/publisher/type:** Presenter Tam Nguyen, GSA Office of Government-wide Policy; team credits Nguyen, Moses Ndebugre, Dheeraj Arremsetty; NIST-hosted forum slides, primary for authors' proposals.
- **Title/URLs:** [Security Considerations for Multi-Agent AI Systems — event record](https://csrc.nist.gov/Presentations/2026/security-considerations-for-multi-agent-ai-sys-1); [22-page slide deck](https://csrc.nist.gov/csrc/media/presentations/2026/security-considerations-for-multi-agent-ai-sys-(1)/images-media/02-security_considerations_for_multi-agent_ai_systems-nguyen.pdf).
- **Date/version/status:** Presented 2026-09-01; catalog created September 3; no numbered edition; slides say results undergoing ACM peer review.
- **Locators:** PDF indexes 2 (team/method status), 9–13 (memory/identity/observability/shared infrastructure), 17–19 (recommendations).
- **Use/limits:** Deck text inspected; screenshot requests supplied no model-visible image, so chart values not relied upon. Government presentation provenance does not make recommendations a NIST standard or binding GSA policy.

## RP-S23 — Underlying multi-agent contributor paper record

- **Author/publisher/type:** Tam Nguyen, Moses Ndebugre, Dheeraj Arremsetty; arXiv author-submitted research record.
- **Title/URL:** [Security Considerations for Multi-agent Systems](https://arxiv.org/abs/2603.09002).
- **Date/version/status:** v1 2026-03-09; v2 2026-04-26; preprint. Comments identify Crew Scaler response to NIST RFI 2026-00206.
- **Locators:** submission history; author list; comments; abstract methodology.
- **Use/limits:** Metadata/abstract inspected, full paper and scoring dataset not audited. Do not reuse percentage coverage, claimed priority, or validated-framework rankings from this bounded check. Same research lineage as RP-S22, not independent corroboration.

## RP-S24 — NIST IR 8587

- **Author/publisher/type:** Ryan Galluzzo and Andrew Regenscheid (NIST), Stephanie Nelson (Accenture Federal Services), Christine Lazcano (CISA); final NIST implementation report.
- **Title/URLs:** [Protecting Tokens and Assertions from Forgery, Theft, and Misuse: Implementation Recommendations for Agencies and Cloud Service Providers](https://csrc.nist.gov/pubs/ir/8587/final); [final PDF](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8587.pdf).
- **Date/version/status:** Final 2026-09-15; preceding draft 2025-12-22.
- **Locators:** landing document history/abstract; PDF §5.3.1.1–4, printed pp. 30–32 (PDF indexes 37–39); §5.2 verification.
- **Use/limits:** Token/assertion architecture guidance, not an agent authorization standard. Its referenced SP 800-53 release 5.1.1 does not imply that release is the newest 800-53 catalog.

## RP-S25 — NCSC spectrum

- **Author/publisher/type:** Toby W, Principal Security Architect, NCSC; official technical blog/guidance.
- **Title/URL:** [The 'vibe coding spectrum' approach to AI-assisted software development](https://www.ncsc.gov.uk/blogs/the-vibe-coding-spectrum-approach-to-ai-assisted-software-development).
- **Date/version/status:** 2026-06-18; no numbered version, non-normative blog.
- **Locators:** “Vibe coding spectrum”; “It's about oversight”; “Choosing your position.”
- **Use/limits:** Consequence-sensitive oversight; second-agent assistance is suggested without an independence guarantee. Linked empirical studies not revalidated here.

## RP-S26 — ASD/ACSC software-development chapter

- **Author/publisher/type:** Australian Signals Directorate/ACSC; primary government ISM control guidance.
- **Title/URL:** [Guidelines for software development](https://www.cyber.gov.au/business-government/asds-cyber-security-frameworks/ism/cyber-security-guidelines/guidelines-for-software-development).
- **Date/version/status:** Page first published/updated 2026-09-03; September 2026 chapter; individual controls retain own revision dates.
- **Locators:** Context; ISM-2154–2159, Revision 0, Sep-26; ISM-2030 Revision 1, Sep-26; excessive agency and build solution.
- **Use/limits:** Rechecked A-S23; same source, not independent confirmation. Applicability codes NC/OS/P/S/TS are source-specific and not SASDLC assurance levels.

## RP-S27 — SSDF current status index

- **Author/publisher/type:** NIST; primary publication-status index.
- **Title/URL:** [SSDF publications](https://csrc.nist.gov/projects/ssdf/publications).
- **Date/version/status:** Index updated 2026-04-13; lists final 1.1 (2022-02-03), draft 1.2 (2025-12-17), final 800-218A (2024-07-26).
- **Locators:** publications table.
- **Use/limits:** Rechecked A-S01–03 status. Detailed source practice/scope interpretation is explicitly reused from Wave 1 A's inspected PDFs, not a fresh full reread or new independent finding.

## RP-S28 — OWASP agentic threat guide

- **Author/publisher/type:** OWASP GenAI Security Project; primary community threat guide landing page.
- **Title/URL:** [OWASP Top 10 for Agentic Applications for 2026](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/).
- **Date/version/status:** 2025-12-09; 2026 edition.
- **Locators:** About; download metadata.
- **Use/limits:** Rechecked A-S11 bibliographic status; detailed PDF guidance remains reused A-S11. Community threat guidance is not a conformance test, measured frequency ranking or adopted SASDLC taxonomy.

## RP-S29 — SLSA build specification

- **Author/publisher/type:** SLSA community/OpenSSF ecosystem; normative community specification.
- **Title/URL:** [Build: Requirements for producing artifacts](https://slsa.dev/spec/v1.2/build-requirements).
- **Date/version/status:** Approved v1.2; 2025-11-24 release date reused from A-S14/E-S14.
- **Locators:** “Isolation strength” → “Isolated”; provenance requirements.
- **Use/limits:** Rechecked A-S15/E-S03/F-S06 foundation; no independent testing. This level concerns build supply-chain properties, not semantic code safety or SASDLC level equivalence.

## RP-S30 — CISA and partners Secure by Design

- **Author/publisher/type:** CISA and international joint authors; official ASD/ACSC co-author mirror of government guidance.
- **Title/URL:** [Shifting the balance of cybersecurity risk](https://www.cyber.gov.au/business-government/secure-design/secure-by-design/shifting-the-balance-of-cybersecurity-risk).
- **Date/version/status:** First published 2023-04-13, updated 2023-10-17, as recorded in A-S07; body rechecked.
- **Locators:** three principles; Principle 1 → demonstrating → secure defaults/field tests.
- **Use/limits:** Organizational responsibility guidance, not agent-product certification or a deterministic enforcement protocol. Same joint source as Wave 1, not extra independent support by counting every coauthor.

## RP-S31 — NCCoE identity project status

- **Author/publisher/type:** NIST NCCoE; official project page.
- **Title/URL:** [Software and AI Agent Identity and Authorization](https://www.nccoe.nist.gov/projects/software-and-ai-agent-identity-and-authorization).
- **Date/version/status:** Rolling project status; access 2026-09-26; “Reviewing Comments.”
- **Locators:** status; concept-paper explanation; subsequent planning paragraph.
- **Use/limits:** Rechecked A-S26. Concept paper concerns potential project scope; no finalized agent-identity standard inferred. Full concept paper not re-reviewed.
