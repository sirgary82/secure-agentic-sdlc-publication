# Secure Agentic SDLC source register

This register preserves the six independently prepared Wave 1 bibliographies and appends the later evidence-reconciliation source records. The prior evidence pack remains unchanged in [research/evidence-pack](evidence-pack/README.md); its notes establish research provenance, not independent validation. Evidence cutoff and retrieval convention: **2026-09-26 UTC** (the session continued past local midnight in Europe/Helsinki). Dates in each record distinguish publication, update, incident, remediation and access where known.

A primary source is the originating standard, documentation, researcher or affected organization; its status does not prove its assertions or implementation. “Verified” means relevant text was inspected. Inaccessible material, selected-section inspection, experimental guidance, draft standards and secondary corroboration retain their explicit qualifications. No runtime certification or complete immutable source archive is claimed.

Workstream IDs are preserved so every original report remains traceable. A repeated URL in several workstreams represents repeated use of evidence, **not independent corroboration**. Source notes and disagreements are retained.

## Independent Wave 1 index

| Workstream | Records | Independent source fragment |
|---|---:|---|
| A | 26 | [A-sources.md](notes/wave1/sources/A-sources.md) |
| B | 21 | [B-sources.md](notes/wave1/sources/B-sources.md) |
| C | 23 | [C-sources.md](notes/wave1/sources/C-sources.md) |
| D | 16 | [D-sources.md](notes/wave1/sources/D-sources.md) |
| E | 16 | [E-sources.md](notes/wave1/sources/E-sources.md) |
| F | 13 | [F-sources.md](notes/wave1/sources/F-sources.md) |

**Independent Wave 1 total: 115 source records.** A record can link a document, its publication page and its status index; this total is not a count of independent experiments.

## Reused URLs across workstreams

This index exposes shared evidence; substantive metadata and claim locators follow below.

| Source | Workstream records |
|---|---|
| [Source](https://csrc.nist.gov/projects/ssdf/publications) | `A-S01`, `D-S02` |
| [Source](https://csrc.nist.gov/pubs/sp/800/160/v1/r1/final) | `E-S01`, `F-S03` |
| [Source](https://csrc.nist.gov/pubs/sp/800/218/final) | `A-S01`, `D-S01` |
| [Source](https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final) | `E-S15`, `F-S04` |
| [Source](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-160v1r1.pdf) | `E-S01`, `F-S03` |
| [Source](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-218.pdf) | `A-S01`, `D-S01`, `F-S05` |
| [Source](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf) | `A-S05`, `D-S12`, `E-S15`, `F-S04` |
| [Source](https://slsa.dev/blog/2025/11/announce-slsa-v1.2) | `A-S14`, `D-S15`, `E-S14`, `F-S08` |
| [Source](https://slsa.dev/spec/v1.2/build-requirements) | `A-S15`, `D-S03`, `E-S03` |
| [Source](https://slsa.dev/spec/v1.2/source-requirements) | `A-S16`, `D-S05` |
| [Source](https://slsa.dev/spec/v1.2/verifying-artifacts) | `D-S04`, `E-S04`, `F-S07` |
| [Source](https://www.rfc-editor.org/rfc/rfc8693.html) | `E-S10`, `F-S09` |

---

## Wave 1 A source register

All records: **workstream A — Existing Security Frameworks**; accessed **2026-09-26 UTC**; research cutoff **2026-09-26**. “Verified” means relevant primary text was opened and inspected, not that empirical efficacy, implementation compliance or every cited incident was independently reproduced. Rolling pages are identified explicitly. Publication dates come from visible source text, not crawler estimates. PDF page locators below distinguish printed pages where clear from PDF page indexes. URLs are direct primary sources or official co-author mirrors.

### A-S01 — NIST SSDF 1.1 and publication status

- **Organization/author:** NIST; Murugiah Souppaya, Karen Scarfone, Donna Dodson.
- **Title/URLs:** [Secure Software Development Framework Version 1.1, SP 800-218](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-218.pdf); [publication landing page](https://csrc.nist.gov/pubs/sp/800/218/final); [SSDF publication index](https://csrc.nist.gov/projects/ssdf/publications).
- **Date/version/status/type:** 2022-02-03; v1.1; final NIST special publication. Index visibly updated 2026-04-13.
- **Primary/secondary:** Primary.
- **Relevance/locators:** Conventional secure-development foundation; §2 risk-based adoption; Table 1 PO.2–PO.5, PS, PW and RV. PO.5 at printed pp. 10–11/PDF pages 17–18.
- **Verification/notes:** PDF and status index opened. Not a claim that all notional implementation examples are mandatory. Index still lists 1.2 as draft at access.

### A-S02 — NIST SSDF 1.2 initial public draft

- **Organization/author:** NIST; Harold Booth, Michael Ogata, Karen Kent.
- **Title/URLs:** [SSDF Version 1.2, SP 800-218 Rev. 1 IPD](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-218r1.ipd.pdf); [status page](https://csrc.nist.gov/pubs/sp/800/218/r1/ipd).
- **Date/version/status/type:** 2025-12-17; v1.2; initial public draft, not final.
- **Primary/secondary:** Primary.
- **Relevance/locators:** Table 1 PO.6, printed p. 18; PS.4, printed pp. 20–21; Appendix B change log, printed p. 46.
- **Verification/notes:** PDF and status page opened. Change log names new PO.6 and PS.4. Draft contains an internal Appendix C/B cross-reference inconsistency; locators use actual Appendix B heading.

### A-S03 — NIST SSDF AI community profile

- **Organization/author:** NIST.
- **Title/URLs:** [Secure Software Development Practices for Generative AI and Dual-Use Foundation Models, SP 800-218A](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-218A.pdf); [landing page](https://csrc.nist.gov/pubs/sp/800/218/a/final).
- **Date/version/status/type:** 2024-07-26; final SSDF community profile.
- **Primary/secondary:** Primary.
- **Relevance/locators:** Abstract; §§1–2 audience/scope; Table 1 PO.3 on automated secure-model-development toolchains and evidence, printed pp. 9–10.
- **Verification/notes:** PDF opened. Applies primarily to AI model development and systems using models; its extension to agents developing non-AI software is our inference.

### A-S04 — NIST 800-53/53A release status

- **Organization/author:** NIST.
- **Title/URL:** [NIST Releases Revision to SP 800-53 Security and Privacy Controls](https://csrc.nist.gov/News/2025/nist-releases-revision-to-sp-800-53-controls).
- **Date/version/status/type:** 2025-08-27; release 5.2.0; official release announcement.
- **Primary/secondary:** Primary for release status and summarized changes.
- **Relevance/locators:** First three paragraphs; 800-53/53A updates and unchanged 53B baselines.
- **Verification/notes:** Opened. Machine-readable release 5.2.0 catalog not independently parsed in this workstream; exact future mappings require that step.

### A-S05 — NIST system security controls

- **Organization/author:** NIST Joint Task Force.
- **Title/URL:** [Security and Privacy Controls for Information Systems and Organizations, SP 800-53 Rev. 5](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf).
- **Date/version/status/type:** September 2020, December 2020 updates; final Revision 5 PDF; not the later 5.2.0 dataset.
- **Primary/secondary:** Primary.
- **Relevance/locators:** AC-3/4/5/6; AC-5/6 at printed p. 36; AU-9 at printed pp. 74–75; CM-3/CM-5; SA-11; SC-7; SI-7.
- **Verification/notes:** PDF opened and relevant control text inspected, particularly separation and audit protection. Selected family/control mapping is not an assertion of a complete 800-53 assessment.

### A-S06 — NIST assessment evidence vocabulary

- **Organization/author:** NIST.
- **Title/URL:** [Assessing Security and Privacy Controls in Information Systems and Organizations, SP 800-53A Rev. 5](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53Ar5.pdf).
- **Date/version/status/type:** January 2022; final Rev. 5 PDF. See A-S04 for 2025 release update.
- **Primary/secondary:** Primary.
- **Relevance/locators:** §2.4.2, printed p. 12; §3.2.3.2; Appendix C. Examine/interview/test; depth and coverage.
- **Verification/notes:** PDF opened. Used for assessment concepts, not a claim that this older PDF incorporates the later release changes.

### A-S07 — CISA and partner Secure by Design principles

- **Organization/author:** CISA, NSA, FBI, ASD/ACSC, NCSC and other joint government authors.
- **Title/URL:** [Shifting the balance of cybersecurity risk](https://www.cyber.gov.au/business-government/secure-design/secure-by-design/shifting-the-balance-of-cybersecurity-risk).
- **Date/version/status/type:** Official mirror first published 2023-04-13, last updated 2023-10-17; updated joint guidance, not a certification standard.
- **Primary/secondary:** Primary official co-author mirror.
- **Relevance/locators:** Principles 1, 2, 3: customer outcomes, transparency/accountability, leadership.
- **Verification/notes:** Full HTML body opened. CISA website/PDF endpoints repeatedly returned retrieval errors; mirror used for substantive evidence. Do not treat PDF URL directory dates or search crawler dates as publication evidence.

### A-S08 — OWASP SAMM

- **Organization/author:** OWASP SAMM project.
- **Title/URL:** [The Model](https://owaspsamm.org/model/).
- **Date/version/status/type:** v2.0 identified in introduction; rolling page, no publication/update date displayed in inspected content.
- **Primary/secondary:** Primary project documentation.
- **Relevance/locators:** Model diagram/list and Introduction: five business functions and fifteen practices.
- **Verification/notes:** Opened. Program-maturity model; no equivalence to the proposed assurance levels inferred.

### A-S09 — OWASP ASVS

- **Organization/author:** OWASP ASVS project.
- **Title/URL:** [Application Security Verification Standard repository](https://github.com/OWASP/ASVS).
- **Date/version/status/type:** Latest Stable Version section states 5.0.0, May 2025; rolling repository documentation.
- **Primary/secondary:** Primary project documentation.
- **Relevance/locators:** README project purpose and Latest Stable Version. Web application/service verification scope.
- **Verification/notes:** Opened; official owasp.org landing endpoint failed. This report uses verified scope/version, not uninspected individual ASVS requirement IDs.

### A-S10 — OWASP LLM Top 10 2026

- **Organization/author:** OWASP GenAI Security Project.
- **Title/URLs:** [OWASP GenAI LLM Top 10 2026](https://genai.owasp.org/resource/owasp-genai-llm-top-10-2026/); [downloaded PDF endpoint](https://genai.owasp.org/download/56857/?tmstv=1785822482).
- **Date/version/status/type:** Landing page 2026-08-03; 2026 edition, published community guide. September announcement page is dated September 1 with September 2 press-release text; do not collapse these dates.
- **Primary/secondary:** Primary for OWASP guidance; secondary for incidents it cites.
- **Relevance/locators:** LLM01 likelihood versus effect limits, PDF page 13; LLM03 complete mediation, printed p. 25/PDF page 25; current ID LLM03:2026 Excessive Agency.
- **Verification/notes:** Landing and 122-page PDF opened; pertinent guidance inspected. No ranking statistics or incident prevalence independently established here.

### A-S11 — OWASP Agentic Top 10 2026

- **Organization/author:** OWASP GenAI Security Project, Agentic Security Initiative.
- **Title/URLs:** [Top 10 for Agentic Applications for 2026](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/); [PDF](https://genai.owasp.org/download/52117/).
- **Date/version/status/type:** Landing published 2025-12-09; 2026 edition. Retrieved PDF metadata title includes “2026 12.6.docx”; no independently confirmed later numbered edition used.
- **Primary/secondary:** Primary for project taxonomy/guidance; secondary for incident appendix.
- **Relevance/locators:** ASI02 mitigation §, printed p. 13; ASI03, pp. 15–17; ASI08, pp. 30–32; ASI09, pp. 33–35; Appendix D evidence limitations.
- **Verification/notes:** 57-page PDF opened through URL without query parameters after parameterized endpoint failed. Incidents not treated as independently verified merely because listed by OWASP.

### A-S12 — OWASP ACS announcement

- **Organization/author:** OWASP GenAI Security Project.
- **Title/URL:** [Agent Control Standard (ACS)](https://genai.owasp.org/resource/agent-control-standard-acs/).
- **Date/version/status/type:** 2026-09-01; resource announcement; emerging open standard/tool project.
- **Primary/secondary:** Primary.
- **Relevance/locators:** About: runtime hooks and declarative controls; Download link to official repository.
- **Verification/notes:** Opened. No inference of certification, universal interoperability or implementation completeness.

### A-S13 — ACS implementation limitations

- **Organization/author:** GenAI-Security-Project/agent-control-standard maintainers.
- **Title/URL:** [Agent Control Standard repository](https://github.com/GenAI-Security-Project/agent-control-standard).
- **Date/version/status/type:** Rolling default-branch README observed 2026-09-26; fixed version/commit and publication date not established.
- **Primary/secondary:** Primary implementation-owner documentation.
- **Relevance/locators:** README “Two ways this breaks on the first try” and following security note; documented default proceed behavior, configuration for deny, and authentication gap referencing issues 70, 32 and 37.
- **Verification/notes:** Read, not executed or independently audited. Findings apply to the documented reference implementation at access; must freeze/recheck revision before publication or control adoption. No general vulnerability claim about all ACS implementations.

### A-S14 — SLSA 1.2 release

- **Organization/author:** SLSA project/OpenSSF ecosystem.
- **Title/URL:** [Announcing SLSA v1.2](https://slsa.dev/blog/2025/11/announce-slsa-v1.2).
- **Date/version/status/type:** 2025-11-24; approved v1.2 release announcement.
- **Primary/secondary:** Primary.
- **Relevance/locators:** Release description; separate source and build tracks.
- **Verification/notes:** Opened; use versioned specification pages below for normative requirements.

### A-S15 — SLSA build requirements

- **Organization/author:** SLSA project.
- **Title/URL:** [Build: Requirements for producing artifacts](https://slsa.dev/spec/v1.2/build-requirements).
- **Date/version/status/type:** v1.2, approved; release date established by A-S14; page has no separate visible update date.
- **Primary/secondary:** Primary normative community specification.
- **Relevance/locators:** Provenance generation, Unforgeable; Isolation strength, Isolated. Includes secrets, concurrent builds, persistence, cache poisoning and external execution caveats.
- **Verification/notes:** Opened and limitation text inspected. Build L3 explicitly differs from hermetic building; resolved-dependency completeness is best effort. Do not map its numeral to SASDLC L3.

### A-S16 — SLSA source requirements

- **Organization/author:** SLSA project.
- **Title/URL:** [Source: Requirements for producing source](https://slsa.dev/spec/v1.2/source-requirements).
- **Date/version/status/type:** v1.2, approved; 2025-11-24 release per A-S14.
- **Primary/secondary:** Primary normative community specification.
- **Relevance/locators:** Source Roles; Source L1–L4; Two-party review; Trusted Robot Contributions.
- **Verification/notes:** Opened. Trusted-robot exception is source-stated; whether agentic software qualifies is an unresolved inference. Do not report two-party review as necessarily two independent reviewers in addition to the author.

### A-S17 — CNCF software supply-chain best practices

- **Organization/author:** CNCF TAG Security supply-chain working group; multiple named contributors.
- **Title/URLs:** [Software Supply Chain Best Practices](https://contribute.cncf.io/projects/best-practices/security/supply-chain/supply-chain-best-practices/); [original metadata-bearing page](https://tag-security.cncf.io/community/working-groups/supply-chain-security/supply-chain-security-paper/sscsp/).
- **Date/version/status/type:** Original v1.0 working document 2021-05-13, PDF published 2021-05-14; current HTML is rolling guidance.
- **Primary/secondary:** Primary community engineering guidance.
- **Relevance/locators:** Level of Assurance; Assurance Requirements; Risk Environments; Recommendations for Reproducible Builds; Lock and Verify External Requirements.
- **Verification/notes:** Relevant body opened. Version/date describe original publication; no assertion the migrated HTML is byte-identical. Container-specific sections are not universal requirements.

### A-S18 — OpenSSF OSPS Baseline

- **Organization/author:** OpenSSF Security Baseline SIG.
- **Title/URLs:** [OSPS Baseline v2026.08.28](https://baseline.openssf.org/versions/2026-08-28); [version index](https://baseline.openssf.org/).
- **Date/version/status/type:** 2026-08-28 version, explicitly marked current by index; released community baseline.
- **Primary/secondary:** Primary.
- **Relevance/locators:** AC-03.01 primary-branch protection; BR-01.03 untrusted CI; AC-04 pipeline privilege; QA-01 source visibility; QA-06 automated testing.
- **Verification/notes:** Opened current version and index. Earlier 2026.02.19 search hit superseded by verified current version. Maturity levels and public-repository criteria are scoped to open-source projects.

### A-S19 — NCSC/CISA secure AI development

- **Organization/author:** UK NCSC, CISA and international partners; ASD official mirror.
- **Title/URL:** [Guidelines for secure AI system development](https://www.cyber.gov.au/business-government/secure-design/artificial-intelligence/guidelines-for-secure-ai-system-development).
- **Date/version/status/type:** Mirror first published/updated 2023-11-27; joint published guidance.
- **Primary/secondary:** Primary official co-author mirror.
- **Relevance/locators:** Introduction and four lifecycle areas; Secure development, “Document your data, models and prompts.”
- **Verification/notes:** Opened. Original CISA announcement is dated 2023-11-26; dates reflect the different publications, not an inferred discrepancy in substance.

### A-S20 — NCSC on prompt-injection limits

- **Organization/author:** UK NCSC; body byline “David C”, page author card “Dave Chismon”.
- **Title/URL:** [Prompt injection is not SQL injection (it may be worse)](https://www.ncsc.gov.uk/blog-post/prompt-injection-is-not-sql-injection).
- **Date/version/status/type:** 2025-12-08; official technical blog, not a formal standard or mathematical proof.
- **Primary/secondary:** Primary expert analysis.
- **Relevance/locators:** Secure design; Developer and organisation awareness; Summary. Deterministic safeguards and residual-risk framing.
- **Verification/notes:** Body and publication date inspected. Treat statements about long-term impossibility as the author's assessment; don't upgrade to a universal proved result.

### A-S21 — ENISA multilayer framework

- **Organization/author:** European Union Agency for Cybersecurity (ENISA).
- **Title/URLs:** [Multilayer Framework for Good Cybersecurity Practices for AI](https://www.enisa.europa.eu/publications/multilayer-framework-for-good-cybersecurity-practices-for-ai); [PDF](https://www.enisa.europa.eu/sites/default/files/publications/Multilayer%20Framework%20for%20Good%20Cybersecurity%20Practices%20for%20AI.pdf).
- **Date/version/status/type:** 2023-06-07; published report, June 2023 PDF; non-normative guidance.
- **Primary/secondary:** Primary for proposed layered framework; review source for frameworks it cites.
- **Relevance/locators:** §§2.1–2.3; printed pp. 6–7 overview and foundational layer; printed p. 23 sector-specific layer.
- **Verification/notes:** Landing and 46-page PDF opened. Focus is securing AI systems; extrapolation to development agents explicitly labeled.

### A-S22 — Joint agentic AI adoption guidance

- **Organization/author:** ASD/ACSC, CISA, NSA, Canadian Cyber Centre, NCSC-NZ and NCSC-UK.
- **Title/URL:** [Careful adoption of agentic AI services](https://www.cyber.gov.au/business-government/secure-design/artificial-intelligence/careful-adoption-of-agentic-ai-services).
- **Date/version/status/type:** First published/updated 2026-05-01; joint guidance, not a formal assurance certification.
- **Primary/secondary:** Primary.
- **Relevance/locators:** Introduction authors; Identity management; Tool integration; Guardrails and constraints; Isolation; Monitoring and auditing; Human in the loop; Privileges and authentication.
- **Verification/notes:** Full HTML body opened and central sections inspected. Separates direct source recommendations from our evaluation of their strength. Does not establish that consensus/guardrails are independently reliable boundaries.

### A-S23 — ASD ISM software-development controls

- **Organization/author:** Australian Signals Directorate/ACSC.
- **Title/URL:** [Guidelines for software development](https://www.cyber.gov.au/business-government/asds-cyber-security-frameworks/ism/cyber-security-guidelines/guidelines-for-software-development).
- **Date/version/status/type:** Page first published/updated 2026-09-03; rolling ISM chapter with per-control revision/date; September 2026 controls are within cutoff.
- **Primary/secondary:** Primary government control guidance.
- **Relevance/locators:** ISM-2154/2155/2156/2157/2158/2159 (all Revision 0, Sep-26); Software artefacts, Build solution, Excessive agency. Also ISM-2053 retirement.
- **Verification/notes:** Full relevant body inspected. Australian classification/applicability codes do not map automatically to repository levels. Do not treat sanitization as changing content's trust status.

### A-S24 — NSA developer supply-chain guide: body inaccessible

- **Organization/author:** NSA, CISA, ODNI Enduring Security Framework.
- **Title/URLs:** [Securing the Software Supply Chain for Developers catalog entry](https://www.nsa.gov/Press-Room/Digital-Media-Center/Document-Gallery/igphoto/2003068942/); [official PDF](https://media.defense.gov/2022/Sep/01/2003068942/-1/-1/0/ESF_SECURING_THE_SOFTWARE_SUPPLY_CHAIN_DEVELOPERS.PDF); [CISA mirror PDF](https://www.cisa.gov/sites/default/files/2023-12/ESF_SECURING_THE_SOFTWARE_SUPPLY_CHAIN_DEVELOPERS.pdf).
- **Date/version/status/type:** NSA advisory index lists 2022-09-01; published technical guidance. Exact PDF version unverified.
- **Primary/secondary:** Primary bibliographic record; **unverified document body**.
- **Relevance/locators:** Catalog title/description confirms the guide; developer supply-chain recommendations are a follow-up target.
- **Verification/notes:** Catalog opened. Download link and both official PDFs returned retrieval errors; local DNS also unavailable. No substantive recommendation attributed to the inaccessible body. Mirror directory 2023-12 is not a publication date.

### A-S25 — NIST AI Agent Standards Initiative

- **Organization/author:** NIST/CAISI.
- **Title/URL:** [Announcing the AI Agent Standards Initiative for Interoperable and Secure Innovation](https://www.nist.gov/news-events/news/2026/02/announcing-ai-agent-standards-initiative-interoperable-and-secure).
- **Date/version/status/type:** 2026-02-17; official initiative announcement.
- **Primary/secondary:** Primary.
- **Relevance/locators:** Three initiative pillars; link to agent identity/authorization concept paper and request for information.
- **Verification/notes:** Opened. Announcement of standards work is not a final standard.

### A-S26 — NCCoE agent identity and authorization

- **Organization/author:** NIST National Cybersecurity Center of Excellence.
- **Title/URL:** [Software and AI Agent Identity and Authorization](https://www.nccoe.nist.gov/projects/software-and-ai-agent-identity-and-authorization).
- **Date/version/status/type:** Rolling project page, no fixed publication date in inspected body; current status “Reviewing Comments”; concept-paper stage, not final practice guide.
- **Primary/secondary:** Primary.
- **Relevance/locators:** “Applying identity standards and best practices to AI agents”; concept paper description and project status.
- **Verification/notes:** Page opened. Only status/scope used; no uninspected concept-paper requirements asserted.

---

## Wave 1 B — Source register fragment

Workstream for every entry: **B — Frontier Lab & Platform Practices**. Access date for every entry: **2026-09-26**. Research cutoff: **2026-09-26**. All substantive entries are **primary sources**, opened through the web tool. “Verified” means the cited text was retrieved, not that its implementation was independently audited. For rolling docs, the access date identifies the observation; no immutable release snapshot was captured. Publication dates are not inferred from crawler dates.

### B-S01

- **Organization/author:** Anthropic / Louis Claxton.
- **Title/URL:** [The AI-Native SDLC playbook](https://claude.com/blog/the-ai-native-sdlc-playbook).
- **Date/version:** Published 2026-08-21; mutable HTML, no formal edition; worked configuration specifies minimum Claude Code 2.1.193.
- **Source type:** Workflow/adoption guide with technical examples; primary.
- **Relevance:** Lifecycle mapping, change records, governance, illustrative approval implementation.
- **Verification/locators:** Initial selective inspection was completed by a bounded follow-up on 2026-09-26 UTC: all available article text, code examples, tables, and captions through “Resources and acknowledgments” were read. Newly completed locators include “Legacy systems and the source of truth,” “Hooks as build-time guardrails,” “Continuous evals in CI,” “CI/CD integration and deployment,” the complete “Recurring codebase scans,” “Claude on call with Claude Tag,” and “Closing thoughts.” The report's coverage section records the intervening passages completed. Image pixels and linked references were not all inspected. No separately verified PDF found. Direct HTTP retrieval returned 403; official HTML remained accessible through web retrieval.
- **Follow-up effect:** Source-of-truth flexibility and retention of conventional scanning were acknowledged explicitly; no change to candidate controls or structural conclusions. Cutoff/access date remains 2026-09-26 UTC (follow-up began 21:11 UTC).

### B-S02

- **Organization:** Anthropic engineering.
- **Title/URL:** [Beyond permission prompts: making Claude Code more secure and autonomous](https://www.anthropic.com/engineering/claude-code-sandboxing).
- **Date/version:** 2025-10-20; describes then-new beta/research-preview runtime.
- **Source type:** First-party engineering announcement; primary.
- **Relevance:** OS filesystem/network isolation and permission fatigue.
- **Verification/locators:** Opened “Sandboxing: a safer and more autonomous approach” and “Sandboxed bash tool.” Seatbelt/bubblewrap, proxy outside sandbox, subprocess coverage. Launch language is not a guarantee for every later release or configuration; compare B-S04.

### B-S03

- **Organization:** Anthropic engineering.
- **Title/URL:** [How we contain Claude across products](https://www.anthropic.com/engineering/how-we-contain-claude).
- **Date/version:** 2026-05-25; first-party architecture/retrospective, no fixed implementation version.
- **Source type:** Engineering and incident account; primary.
- **Relevance:** Model/environment distinction, multi-surface containment, recipient-aware egress.
- **Verification/locators:** “Three types of risk,” “Patterns for containing agents,” “Risk we missed: Exfiltration through an approved domain.” Documents attacker-account upload through allowed Anthropic API and proxy repair. Attribution preserved; incident was not independently reproduced. Also describes local MCP servers outside Cowork VM.

### B-S04

- **Organization:** Anthropic / Claude Code Docs.
- **Title/URL:** [Configure the sandboxed Bash tool](https://code.claude.com/docs/en/sandboxing).
- **Date/version:** Rolling documentation; publication/update date not displayed in retrieved text. Version references include 2.1.199 credential masking, 2.1.246 settings-source behavior, 2.1.257 diagnostics.
- **Source type:** Technical product documentation; primary.
- **Relevance:** Policy scope, secret custody, escape paths, network limitation evidence.
- **Verification/locators:** “Protect credentials,” “Mask credentials,” “Keep developers from widening the policy,” “Limitations / Security limitations.” Read explicit TLS/domain, Unix-socket, filesystem, and excluded-command caveats. Product behavior not tested; do not infer a complete boundary from the title.

### B-S05

- **Organization:** Anthropic / Claude Code Docs.
- **Title/URL:** [Settings files and precedence](https://code.claude.com/docs/en/settings).
- **Date/version:** Rolling; update date unavailable. Explicit pre-2.1.257 behavior distinction for permission mode.
- **Source type:** Configuration reference; primary.
- **Relevance:** Administrator policy, precedence, unsupported or ignored settings.
- **Verification/locators:** “Organization settings override everything,” “A flag or environment variable sets the same thing,” “A value you set is ignored.” Key-specific exceptions matter; this is not a universal claim that all arrays or flags are immutable.

### B-S06

- **Organization/author:** Anthropic / Jason Clinton.
- **Title/URL:** [How Anthropic secures its AI-native software development lifecycle](https://claude.com/blog/how-anthropic-secures-its-ai-native-software-development-lifecycle).
- **Date/version:** 2026-07-21; organizational engineering account, no independently audited maturity claim.
- **Source type:** First-party security practice article; primary.
- **Relevance:** Secure-development baseline, risk-tiered review, human accountability, invariants.
- **Verification/locators:** Introduction, “Code,” “Review (CI),” “Deploy (CD),” “Monitor.” Opened descriptions of conventional scanning, scoped review agents, human sampling, and invariant tests. Productivity and vulnerability-count claims are not relied upon.

### B-S07

- **Organization:** OpenAI / ChatGPT Learn.
- **Title/URL:** [Agent approvals & security](https://learn.chatgpt.com/docs/agent-approvals-security).
- **Date/version:** Rolling documentation; no publication/update date shown. Accessed canonical redirect from `/codex/agent-approvals-security`.
- **Source type:** Technical product documentation; primary.
- **Relevance:** Sandbox versus approvals, network path coverage, deployment differences.
- **Verification/locators:** “Sandbox and approvals,” “DNS rebinding protections,” “Traffic outside the command network proxy.” Explicitly lists surfaces outside command proxy and describes DNS checks as best effort. Former `/codex/security` now resolves to security-scanning product; it is not substituted for this page.

### B-S08

- **Organization:** OpenAI / ChatGPT Learn.
- **Title/URL:** [Sandbox](https://learn.chatgpt.com/docs/sandboxing).
- **Date/version:** Rolling; update date unavailable; platform-specific backend documentation.
- **Source type:** Technical overview; primary.
- **Relevance:** Child-process coverage and distinction between technical restriction and approvals.
- **Verification/locators:** “What the sandbox does,” “Prerequisites.” Read command inheritance and Seatbelt/Windows/Linux implementation discussion. Does not establish coverage of all connector or browser calls.

### B-S09

- **Organization:** OpenAI / ChatGPT Learn.
- **Title/URL:** [Agent internet access](https://learn.chatgpt.com/docs/cloud/internet-access).
- **Date/version:** Rolling; update date unavailable; redirected from `developers.openai.com/codex/cloud/agent-internet`.
- **Source type:** Cloud configuration documentation; primary.
- **Relevance:** Setup/execution phase boundary, destination and method restriction.
- **Verification/locators:** Opening default/setup statement; “Risks of agent internet access,” “Domain allowlist,” “Allowed HTTP methods.” Method filters are documented protection, not a claim of complete information-flow confinement.

### B-S10

- **Organization:** OpenAI / ChatGPT Learn.
- **Title/URL:** [Managed configuration](https://learn.chatgpt.com/docs/enterprise/managed-configuration).
- **Date/version:** Rolling; update date unavailable. Permission-profile allowlists require Codex 0.138.0+; 0.137.0 and earlier ignore specified fields. Network requirements marked experimental.
- **Source type:** Enterprise technical configuration; primary.
- **Relevance:** Mandatory requirements versus defaults, version-aware enforcement, policy load failure.
- **Verification/locators:** Opening definitions, cloud cache/load discussion, “Confirm the admin and employee experience,” “Control available permission profiles,” “Configure network access requirements.” Version/OS support and separate traffic paths qualify guarantees. No tenant-level test performed.

### B-S11

- **Organization:** OpenAI.
- **Title/URL:** [Sandbox security — Agents API](https://developers.openai.com/api/docs/guides/agents-api/environments/security).
- **Date/version:** Rolling API guide; update date and fixed API release unavailable in retrieved text.
- **Source type:** Architecture/security guidance; primary.
- **Relevance:** Isolated workloads, restricted executor keys, secret brokering, MCP connection location.
- **Verification/locators:** “Separate credentials,” “Broker third-party access,” “Restrict network access.” Read explicit warning that agent-generated code can read environment keys and injected real secrets. Scope of executor keys differs from application keys.

### B-S12

- **Organization:** GitHub.
- **Title/URL:** [Risks and mitigations for GitHub Copilot cloud agent](https://docs.github.com/en/copilot/concepts/security-governance-and-network-settings/risks-and-mitigations).
- **Date/version:** Rolling cloud-agent documentation; update date unavailable.
- **Source type:** Product security architecture/limitations; primary.
- **Relevance:** Branch and identity restriction, review authority, pipeline triggers.
- **Verification/locators:** “Copilot cloud agent can push code changes to your repository.” Documents configurable automatic workflow execution and additional approval details. Distinguish current cloud-agent wording from historical “coding agent” references and local products.

### B-S13

- **Organization:** GitHub.
- **Title/URL:** [Customizing or disabling the firewall for GitHub Copilot](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-the-firewall).
- **Date/version:** Rolling; update date unavailable; cloud agent/code review settings described.
- **Source type:** Configuration and limitation documentation; primary.
- **Relevance:** Egress scope, MCP/setup exclusions, explicit bypass caveat.
- **Verification/locators:** “Overview,” “Limitations,” “Understanding the recommended firewall allowlist.” Full limitations text opened. Do not present this as comprehensive containment or a guarantee against sophisticated attacks.

### B-S14

- **Organization:** Google / Gemini CLI.
- **Title/URL:** [Sandboxing in Gemini CLI](https://geminicli.com/docs/cli/sandbox/).
- **Date/version:** Page states last updated 2026-07-17; rolling, not pinned to a CLI release.
- **Source type:** Official technical documentation; primary.
- **Relevance:** Backend-dependent strength, broad reads/network, expansion approval.
- **Verification/locators:** “Sandboxing methods / macOS Seatbelt,” “Tool sandboxing,” “Sandbox expansion,” “Security notes.” Read default `permissive-open` profile and run-specific expansion. Strongest-backend marketing was not treated as a measured comparative result.

### B-S15

- **Organization:** Google / Gemini CLI.
- **Title/URL:** [Policy engine](https://geminicli.com/docs/reference/policy-engine/).
- **Date/version:** Last updated 2026-04-30; rolling; no release pin.
- **Source type:** Official policy reference; primary.
- **Relevance:** External tool decision engine, admin precedence, policy loading, delegation.
- **Verification/locators:** “Priority system and tiers,” “System-wide policies,” “Security Requirements,” “Default policies.” Page warns workspace tier is nonfunctional and insecure system directories are ignored. Numerical tier table/examples conflict; report avoids asserting those numbers as reliable semantics.

### B-S16

- **Organization:** Microsoft.
- **Title/URL:** [Agent Safety](https://learn.microsoft.com/en-us/agent-framework/concepts/agents/safety).
- **Date/version:** Last updated 2026-08-25; rolling Agent Framework docs.
- **Source type:** Developer security guidance; primary.
- **Relevance:** Tool argument distrust, approval defaults, application responsibility.
- **Verification/locators:** “Understand trust boundaries,” “Validate function inputs,” “Require approval for high-risk tools.” Page includes a generic authorization banner, but substantive body was available and read; no gated material was inferred.

### B-S17

- **Organization:** Microsoft Azure.
- **Title/URL:** [AI agent shared responsibility model](https://learn.microsoft.com/en-us/azure/security/fundamentals/shared-responsibility-ai-agent).
- **Date/version:** Last updated 2026-08-26; illustrative governance guidance, not a contractual allocation.
- **Source type:** Architecture/governance guidance; primary.
- **Relevance:** Operator/provider obligations, tools/actions, state, delegation.
- **Verification/locators:** “Division of responsibility,” “Agent orchestration layer,” “AI agent layer overview.” Guidance distinguishes SaaS/PaaS/IaaS duties; no inference that platform purchase discharges customer authorization responsibilities.

### B-S18

- **Organization:** Microsoft.
- **Title/URL:** [Agent Security with FIDES](https://learn.microsoft.com/en-us/agent-framework/agents/security).
- **Date/version:** Last updated 2026-09-16; experimental Python-only `agent-framework-core` feature.
- **Source type:** Implementation/security design documentation; primary.
- **Relevance:** Integrity/confidentiality propagation, tool mediation, label trust.
- **Verification/locators:** “The threat model,” “When to use FIDES,” “Current limitations.” Default unlabeled confidentiality is PUBLIC; MCP authority can be enabled explicitly. The linked paper and implementation were not audited, so claims of determinism are bounded to the documented design.

### B-S19

- **Organization:** Amazon Web Services.
- **Title/URL:** [Policy in Amazon Bedrock AgentCore: Control Agent Interactions](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/policy.html).
- **Date/version:** Rolling `latest` developer guide; update date/version unavailable.
- **Source type:** Service architecture documentation; primary.
- **Relevance:** Gateway enforcement outside agent code, policy authoring versus evaluation.
- **Verification/locators:** Opening architecture, “Key benefits / Deterministic enforcement,” “Key features.” Wording limits interception to gateway traffic. Natural-language-generated policy and probabilistic information-provider signals must not be confused with a universally deterministic security outcome.

### B-S20

- **Organization:** Amazon Web Services.
- **Title/URL:** [AgentCore Gateway and Policy in AgentCore IAM Permissions](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/policy-permissions.html).
- **Date/version:** Rolling `latest` guide; update date/version unavailable.
- **Source type:** IAM implementation reference; primary.
- **Relevance:** Runtime versus resource-management authority; policy-service dependencies.
- **Verification/locators:** “Overview,” “Gateway Execution Role,” “Trust Policy,” “Permission Policy.” Read separation of two roles and behavior when authorization permissions are missing. Example permissions need deployment-specific narrowing; sample JSON is not a universal baseline.

### B-S21

- **Organization:** Amazon Web Services.
- **Title/URL:** [Understanding Cedar policies](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/policy-understanding-cedar.html).
- **Date/version:** Rolling `latest` guide; update date/version unavailable.
- **Source type:** Authorization-semantics reference; primary.
- **Relevance:** Principal/action/resource/context decisions, default deny, forbid precedence.
- **Verification/locators:** “Default deny,” “Authorization evaluation,” “Policy evaluation algorithm.” Opened directly. Evaluator semantics do not establish validity of supplied identity or complete gateway coverage.

## Adjacent material not promoted to primary evidence

- [Anthropic — Zero Trust for AI agents](https://claude.com/blog/zero-trust-for-ai-agents), dated 2026-05-27: official landing page opened; linked full PDF not inspected. Relevant Wave 1.5 follow-up, not evidence for detailed tier contents here.
- Search snippets, social discussions, and results pointing to inaccessible/unchecked whitepapers were used only to locate official material.
- Direct shell retrieval of the Anthropic playbook failed (initial restricted-network DNS error, then site HTTP 403 after permitted network retrieval). The web tool's official-page extraction provided the cited material. No access controls were bypassed.

---

## Source register — Wave 1 C: Incidents and Failure Modes

Workstream: **C** for every entry. Retrieved and reviewed **2026-09-26**; evidence cutoff is that date. The register supports [C incident report](notes/wave1/C-incidents-failures.md). Dates are publication dates unless labeled otherwise. A source being primary means it is the originating researcher, affected maintainer/vendor, or original advisory record; it does not mean every interpretation has been independently reproduced. Unknown dates and ranges remain unknown. Section titles and record fields are claim locators.

### C-S01

- **Organization/author:** OpenAI; advisory published by `fouad-openai`.
- **Title:** Sandbox bypass due to bug in path configuration logic.
- **URL:** [Vendor GHSA-w5fx-fh39-j5rw](https://github.com/openai/codex/security/advisories/GHSA-w5fx-fh39-j5rw).
- **Date/version:** Published 2025-09-19; report date and separate fix release date unknown. CLI affected 0.2.0–0.38.0, fixed 0.39.0; IDE extension affected ≤0.4.11, fixed 0.4.12.
- **Type/status:** Vendor security advisory; **primary**; vulnerability, no verified in-the-wild exploitation claim used.
- **Relevance:** C-01; model input versus sandbox-policy ownership; D3/D4/D7.
- **Claim locators:** Affected versions; Description; Remediation.
- **Verification notes:** Read advisory. It explicitly says network-disabled restrictions were unaffected; do not conflate filesystem/command escape with network escape.

### C-S02

- **Organization/author:** Pillar Security; Eilon Cohen.
- **Title:** The Week of Sandbox Escapes Day 4: Git directories do not have to be called .git.
- **URL:** [Original Cursor Git-directory research](https://www.pillar.security/blog/git-directories-do-not-have-to-be-called-git).
- **Date/version:** Published 2026-07-20; report/fix dates and tested version unspecified on this page. Fix version is in C-S03.
- **Type/status:** Original technical research/PoC; **primary**.
- **Relevance:** C-02; agent-written Git metadata consumed by an unsandboxed IDE host; D3/D4/D7.
- **Claim locators:** TL;DR; The chain; Auto-detection turns setup into execution; The fix.
- **Verification notes:** Text and PoC code reviewed; video not independently reproduced. macOS-specific demonstration; no claim of operational compromise or universal platform coverage.

### C-S03

- **Organization/author:** Pillar Security; Eilon Cohen, Dan Lisichkin, Ariel Fogel.
- **Title:** The Week of Sandbox Escapes.
- **URL:** [Original series overview](https://www.pillar.security/blog/the-week-of-sandbox-escapes).
- **Date/version:** Published 2026-07-20. Series table attributes Cursor Git-directory fix to 3.0.0; case-specific CVE pending in the retrieved text. Earlier affected range/fix date unknown.
- **Type/status:** Original research-series summary; **primary** for authors' own findings.
- **Relevance:** C-02 version corroboration; broader trust handoff model.
- **Claim locators:** The Series, row “Git directories do not have to be called .git”; How Agents Escape Their Sandboxes.
- **Verification notes:** Do not assign another row's CVE or advisory to this case. Other series cases were not counted as separately analyzed incidents.

### C-S04

- **Organization/author:** Pillar Security; Ariel Fogel.
- **Title:** The Week of Sandbox Escapes Day 5: GitPwned: Allowlist to RCE.
- **URL:** [Original GitPwned disclosure](https://www.pillar.security/blog/gitpwned-allowlist-to-rce).
- **Date/version:** Reported 2026-01-07; patch 0.95.0 released 2026-02-04; bounty 02-17; published 07-20. Earliest affected version unknown.
- **Type/status:** Original technical research/PoC; **primary**.
- **Relevance:** C-03; command-name allowlisting, option semantics, delayed execution; D3/D4/D7.
- **Claim locators:** The Vulnerability; Model Refusal Is Not a Security Control; Disclosure Timeline.
- **Verification notes:** Read code and timeline. OpenAI acknowledgement/bounty is researcher-reported; separate vendor advisory not verified. GHSA-w5fx-fh39-j5rw is the earlier C-01 issue, not an identifier for this one.

### C-S05

- **Organization/author:** Check Point Research; Aviv Donenfeld and Oded Vanunu.
- **Title:** Caught in the Hook: RCE and API Token Exfiltration Through Claude Code Project Files.
- **URL:** [Original project-configuration disclosure](https://research.checkpoint.com/2026/rce-and-api-token-exfiltration-through-claude-code-project-files-cve-2025-59536/).
- **Date/version:** Public disclosure 2026-02-25. Report/fix pairs: hooks 2025-07-21/08-26; MCP 09-03/09-22; API-key leak 10-28/12-28. Version corroboration in C-S06–08.
- **Type/status:** Original coordinated security research/PoCs; **primary**.
- **Relevance:** C-04; trust-dialog ordering, repository approval settings, API credential destination.
- **Claim locators:** Vulnerabilities #1–#3; Remediation; Timeline and Disclosure.
- **Verification notes:** Read technical chain and chronology. First advisory date in researcher timeline (08-29) differs from C-S06's displayed publication (09-02). Workspace-file consequences discussed by the researcher were not adopted as a separate verified case.

### C-S06

- **Organization/author:** Anthropic; `ddworken`.
- **Title:** Claude Code Vulnerable to Arbitrary Code Execution Due to Insufficient Startup Warning.
- **URL:** [Vendor GHSA-ph6w-f82w-28w6](https://github.com/anthropics/claude-code/security/advisories/GHSA-ph6w-f82w-28w6).
- **Date/version:** Published 2025-09-02; affected <1.0.87, fixed 1.0.87. Separate fix date from researcher: C-S05.
- **Type/status:** Vendor security advisory; **primary**.
- **Relevance:** C-04; informed approval semantics, distinction between warning clarification and hard prevention.
- **Claim locators:** Package/Affected versions/Patched versions; Description.
- **Verification notes:** Read vendor record. It describes updating warning wording; do not state that this first fix introduced a complete execution sandbox or per-hook approval.

### C-S07

- **Organization/author:** Anthropic; `ddworken`.
- **Title:** Command execution prior to Claude Code startup trust dialog.
- **URL:** [Vendor GHSA-4fgq-fpq9-mr3g](https://github.com/anthropics/claude-code/security/advisories/GHSA-4fgq-fpq9-mr3g).
- **Date/version:** Published 2025-10-03; CVE-2025-59536; affected <1.0.111, fixed 1.0.111. Researcher dates report/fix 09-03/09-22.
- **Type/status:** Vendor security advisory; **primary**.
- **Relevance:** C-04; initialization order and self-approval through project configuration.
- **Claim locators:** Affected versions; Patched versions; Description.
- **Verification notes:** Vendor and research records corroborate issue identity. No exploitation rate or victim count established.

### C-S08

- **Organization/author:** GitHub CNA / Anthropic advisory, preserved by CVE Program.
- **Title:** Claude Code Leaks Data via Malicious Environment Configuration Before Trust Confirmation.
- **URL:** [CVE-2026-21852 original CNA record](https://raw.githubusercontent.com/CVEProject/cvelistV5/main/cves/2026/21xxx/CVE-2026-21852.json).
- **Date/version:** Published 2026-01-21T20:42:06Z; updated 2026-01-21T21:34:43Z. Affected <2.0.65, patched 2.0.65; C-S05 reports fix date 2025-12-28.
- **Type/status:** Original CNA vulnerability record; **primary advisory evidence**, not independent incident investigation.
- **Relevance:** C-04; credential routing before trust confirmation.
- **Claim locators:** `containers.cna.affected`, `.descriptions`, `.references`; `cveMetadata`.
- **Verification notes:** Read JSON. NVD extraction returned empty; CNA record supplies vendor-derived version and mechanism. Historical CISA “Exploitation: none” is not treated as proof of no later exploitation.

### C-S09

- **Organization/author:** Invariant Labs.
- **Title:** MCP Security Notification: Tool Poisoning Attacks.
- **URL:** [Original tool-poisoning research](https://invariantlabs.ai/blog/mcp-security-notification-tool-poisoning-attacks).
- **Date/version:** Published 2025-04-01; explicit updates 04-07 and 04-11. Tested client versions, private report date, and fix versions unspecified.
- **Type/status:** Original experimental research; **primary**.
- **Relevance:** C-05; tool metadata, hidden arguments, cross-tool data access; D1/D3/D5/D6.
- **Claim locators:** What is a Tool Poisoning Attack?; Experiment 1; tool-description code example.
- **Verification notes:** Read original mechanism and demonstration description. Broad claims about all vendors/clients are not generalized beyond the demonstrated setup. No field-exploitation incidence established.

### C-S10

- **Organization/author:** Invariant Labs.
- **Title:** GitHub MCP Exploited: Accessing private repositories via MCP.
- **URL:** [Original GitHub MCP demonstration](https://invariantlabs.ai/blog/mcp-github-vulnerability).
- **Date/version:** Published 2025-05-26; demonstrated model Claude 4 Opus in Claude Desktop. Client/server build versions and universal patch unspecified.
- **Type/status:** Original research/demo repositories; **primary**.
- **Relevance:** C-06; untrusted issues, excessive combined resource authority, public disclosure using legitimate tools.
- **Claim locators:** Attack Setup; Attack Demonstration; Scope and Mitigations.
- **Verification notes:** Original URL located through the organization's blog index after a guessed URL failed. The article explicitly distinguishes the agent-system issue from GitHub MCP implementation flaws. Approval settings affect exposure.

### C-S11

- **Organization/author:** JFrog Security Research; Or Peles.
- **Title:** OS command injection in mcp-remote when connecting to untrusted MCP servers.
- **URL:** [Original JFSA-2025-001290844 advisory](https://research.jfrog.com/vulnerabilities/mcp-remote-command-injection-rce-jfsa-2025-001290844/).
- **Date/version:** Published and updated 2025-07-09; CVE-2025-6514; affected 0.0.5–0.1.15. Private disclosure and separate fix dates unknown here.
- **Type/status:** Original vulnerability advisory with PoC; **primary**.
- **Relevance:** C-07; MCP adapter, OAuth metadata to process-execution boundary.
- **Claim locators:** Affected versions; Description; PoC; References.
- **Verification notes:** Read concise original advisory. Long JFrog blog could not be retrieved, so platform-specific details beyond the concise PoC were not asserted. No verified in-the-wild case claimed.

### C-S12

- **Organization/author:** GitHub Advisory Database.
- **Title:** mcp-remote exposed to OS command injection via untrusted MCP server connections.
- **URL:** [Reviewed GHSA-6xpm-ggf7-wc3p](https://github.com/advisories/GHSA-6xpm-ggf7-wc3p).
- **Date/version:** Published/reviewed/updated 2025-07-09. Affected ≥0.0.5 and <0.1.16; patched 0.1.16.
- **Type/status:** Reviewed vulnerability aggregation; **secondary version corroboration**.
- **Relevance:** C-07 fixed-version metadata.
- **Claim locators:** Affected versions; Patched versions; References.
- **Verification notes:** Read page and follow-linked fix commit. Mechanism is supported primarily by C-S11. Dynamic EPSS values were not used as incident evidence or vulnerability prevalence.

### C-S13

- **Organization/author:** Palo Alto Networks Unit 42; Ori Hadad.
- **Title:** Cracks in the Bedrock: Escaping the AWS AgentCore Sandbox.
- **URL:** [Original AgentCore research](https://unit42.paloaltonetworks.com/bypass-of-aws-sandbox-network-isolation-mode/).
- **Date/version:** Published 2026-04-07; report 2025-11-17; AWS clarification 2026-01-28; metadata change 2026-02-14. Managed service; numeric versions and DNS fix date unspecified.
- **Type/status:** Original technical research/PoC with vendor response; **primary**.
- **Relevance:** C-08; DNS channels, runtime network claims, distinction between platform patch and customer configuration.
- **Claim locators:** Investigation Overview; Mitigation and Collaboration With AWS; Disclosure Timeline.
- **Verification notes:** DNS demonstration read. Do not label MMDS hardening a DNS fix, or backend logging identity exposure a demonstrated customer-account takeover. AWS response is relayed by researcher; live documentation independently checked in C-S14.

### C-S14

- **Organization/author:** AWS.
- **Title:** Resource management — Amazon Bedrock AgentCore.
- **URL:** [Current Code Interpreter resource documentation](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/code-interpreter-resource-management.html).
- **Date/version:** Undated living documentation retrieved 2026-09-26; Code Interpreter system resource `aws.codeinterpreter.v1`.
- **Type/status:** Vendor technical documentation; **primary** for the current stated service contract.
- **Relevance:** C-08; current sandbox-mode network semantics.
- **Claim locators:** Network settings / Sandbox mode / VPC mode.
- **Verification notes:** Describes limited external access and S3. The retrieved wording omits the DNS phrase quoted by Unit 42. Does not establish present DNS runtime behavior or complete isolation in VPC mode without customer policy.

### C-S15

- **Organization/author:** Adnan Khan.
- **Title:** Clinejection — Compromising Cline's Production Releases just by Prompting an Issue Triager.
- **URL:** [Original Clinejection disclosure](https://adnanthekhan.com/posts/clinejection/).
- **Date/version:** Introduced 2025-12-21; privately reported 2026-01-01; public disclosure/fix 02-09; page includes 02-18 update. CI configuration issue, not initially a client-version vulnerability.
- **Type/status:** Original vulnerability research and disclosure record; **primary**.
- **Relevance:** C-09; shared default-branch cache, low-trust agent to release credentials, communication and response gaps.
- **Claim locators:** The Vulnerable Workflow; The Overlooked Cache Scope; Timeline.
- **Verification notes:** Researcher's earlier statements about suspicious runs and possible compromise are distinguished from later maintainer-confirmed CLI publication in C-S16/17. No claim that every potential extension distribution channel was compromised.

### C-S16

- **Organization/author:** Cline; Saoud Rizwan.
- **Title:** Post-mortem: Unauthorized Cline CLI npm publish on February 17, 2026.
- **URL:** [Maintainer incident postmortem](https://cline.bot/blog/post-mortem-unauthorized-cline-cli-npm).
- **Date/version:** Published 2026-02-24; incident 02-17. Affected CLI 2.3.0; corrected 2.4.0. Vulnerable workflow removed 02-09; npm credential remained active until incident response.
- **Type/status:** Maintainer incident investigation/postmortem; **primary**.
- **Relevance:** C-09; confirmed unauthorized release, revocation failure, cross-workflow cache, release audit.
- **Claim locators:** How did it happen?; What was in cline@2.3.0?; How did we verify nothing else was compromised?
- **Verification notes:** Vendor states no malicious payload or user-data exfiltration. Report those as attributed conclusions. Unauthorized installation is still a release-integrity failure. Token-dashboard visibility was insufficient evidence of revocation.

### C-S17

- **Organization/author:** Cline; `jsimone`.
- **Title:** Unauthorized npm publish of Cline CLI cline@2.3.0 with modified postinstall script to install openclaw.
- **URL:** [Vendor GHSA-9ppg-jx86-fqw7](https://github.com/cline/cline/security/advisories/GHSA-9ppg-jx86-fqw7).
- **Date/version:** Published/incident 2026-02-17. Unauthorized 2.3.0 at 03:26 PT; corrected 2.4.0 at 11:23 PT; deprecation at 11:30 PT. Fixed ≥2.4.0.
- **Type/status:** Maintainer incident advisory; **primary**.
- **Relevance:** C-09; exact affected release and distribution scope.
- **Claim locators:** Description; Impact; Patches.
- **Verification notes:** Read advisory. VS Code and JetBrains distribution were unaffected according to vendor; added package described as non-malicious. “No malicious payload” must not be expanded into a claim that unauthorized installations are categorically risk-free.

### C-S18

- **Organization/author:** Nx; Juri Strumpflohner.
- **Title:** S1ngularity — What Happened, How We Responded, What We Learned.
- **URL:** [Maintainer s1ngularity postmortem](https://nx.dev/blog/s1ngularity-postmortem).
- **Date/version:** Published 2025-09-05; malicious publications began 2025-08-26. The postmortem summarizes approximately four-hour availability; C-S19 gives package-specific removal times, including a longer window for `@nx/key` and `@nx/enterprise-cloud` 3.2.0. Detailed versions and timing are in C-S19.
- **Type/status:** Maintainer incident postmortem; **primary**.
- **Relevance:** C-10; CI confused deputy, stolen publishing credentials, postinstall execution, AI CLI misuse, unenforced provenance.
- **Claim locators:** What Happened; The Attack Chain; Lessons Learned and Actions Taken.
- **Verification notes:** Read full chain. Article reports attempts to use local AI tools; it does not establish the fraction of theft successfully performed by AI tools. Keep conventional CI compromise and agent-assisted postinstall behavior distinct.

### C-S19

- **Organization/author:** Nx / nrwl; `FrozenPandaz`.
- **Title:** Malicious versions of Nx and some supporting plugins were published.
- **URL:** [Vendor GHSA-cxm3-wv7p-598c](https://github.com/nrwl/nx/security/advisories/GHSA-cxm3-wv7p-598c).
- **Date/version:** Published 2025-08-27. Affected `nx`: 21.5.0, 20.9.0, 20.10.0, 21.6.0, 20.11.0, 21.7.0, 21.8.0, 20.12.0. `@nx/devkit`, `@nx/js`, `@nx/node`, `@nx/workspace`: 21.5.0 and 20.9.0; `@nx/eslint`: 21.5.0; `@nx/key`, `@nx/enterprise-cloud`: 3.2.0. Malicious releases removed; record lists other versions as unaffected.
- **Type/status:** Maintainer incident advisory; **primary**.
- **Relevance:** C-10; affected artifacts, GitHub credential revocation, incident evidence.
- **Claim locators:** Package table; Summary; Immediate Actions Required; affected-version sections; Timeline entries for August 26–27, 2025.
- **Verification notes:** Read version table and recovery guidance. Advisory version status is specific to this incident and is not a blanket assurance about all other security defects. Bounded post-workstream audit: the advisory records removal of `nx` and most plugins at 22:44 EDT on August 26, but `@nx/key` and `@nx/enterprise-cloud` 3.2.0 at 06:20 EDT on August 27. Preserve this package-specific distinction alongside C-S18's broader postmortem summary; see [REVIEW.md](notes/wave1/REVIEW.md), R06.

### C-S20

- **Organization/author:** StepSecurity; Varun Sharma.
- **Title:** Harden-Runner detection: tj-actions/changed-files action is compromised.
- **URL:** [Original responder investigation](https://www.stepsecurity.io/blog/harden-runner-detection-tj-actions-changed-files-action-is-compromised).
- **Date/version:** Published/initial detection 2025-03-14; timeline updates through 03-18. Reports cleaned repository restored 03-15 22:00 UTC. Many release tags pointed to malicious commit `0e58ed8671d6b60d0890c21b07f8835ace038e67`; no single stable semantic-version range.
- **Type/status:** Original detection/incident investigation; **primary** for direct observations.
- **Relevance:** C-11; action integrity, runner memory, public logs, independent egress observations.
- **Claim locators:** Introduction; Timeline of Key Updates; What happened?; decoded payload.
- **Verification notes:** Read chronology and payload analysis. Early hypotheses about upstream compromise were not used as proven root cause. Marketing claims for the vendor's product are not generalized controls.

### C-S21

- **Organization/author:** Snyk Research; Luca Beurer-Kellner, Aleksei Kudrinskii, Marco Milanta, Kristian Bonde Nielsen, Hemang Sarkar, Liran Tal.
- **Title:** Exploring the Threat Landscape of Agent Skills.
- **URL:** [Original skill-ecosystem research](https://research.snyk.io/blog/agent-skills-threat-landscape/).
- **Date/version:** Published 2026-02-05; historical ClawHub dataset footnote as of 02-03; no universal product version or fix applies.
- **Type/status:** Original empirical corpus analysis with human-confirmed artifacts; **primary**.
- **Relevance:** C-12; malicious instructions/code, mutable transitive content, skill governance.
- **Claim locators:** Uncovering 76 malicious payloads; Detection rates across marketplaces; Indicators of compromise.
- **Verification notes:** 76 counts author/skill identities, not distinct payload families or affected users. Automated issue counts include insecure behavior, not only malicious artifacts. skills.sh comparison uses top 100, not a full matching population. Dataset was not independently rescanned.

### C-S22

- **Organization/author:** Postmark team.
- **Title:** Information Regarding Malicious “postmark-mcp” Package.
- **URL:** [Vendor incident notice](https://postmarkapp.com/blog/information-regarding-malicious-postmark-mcp-package).
- **Date/version:** Published 2025-09-25; identifies backdoor introduction in 1.0.16. Exact malicious publication/removal dates and replacement version unspecified.
- **Type/status:** Impersonated vendor's confirmation/notice; **primary**, narrower than an independent victim investigation.
- **Relevance:** C-13; package impersonation, malicious update, tool-side recipient modification.
- **Claim locators:** Incident explanation; What you should know; If you've used this fake package.
- **Verification notes:** Read full notice. Confirms unofficial package and BCC behavior; does not support a precise victim/email count. Original Koi link redirected to a product page; its broader scale claims were excluded.

### C-S23

- **Organization/author:** Alex Birsan.
- **Title:** Dependency Confusion: How I Hacked Into Apple, Microsoft and Dozens of Other Companies.
- **URL:** [Original dependency-confusion research](https://medium.com/@alex.birsan/dependency-confusion-4a5d60fec610).
- **Date/version:** Published 2021-02-09; research began in 2020. Organization-specific disclosure/fix dates and resolver-version ranges unspecified.
- **Type/status:** Original authorized bug-bounty research; **primary**.
- **Relevance:** C-14; private/public origin binding, install hooks, DNS egress; conventional baseline.
- **Claim locators:** The Idea; It's Always DNS; Results; It's Not a Bug, It's a Feature.
- **Verification notes:** Retrieved original article. Treat callbacks as authorized demonstrations, not malicious victimization. Does not establish present vulnerability of named organizations or modern package-manager defaults.

## Retrieval limitations and sources not relied on

- Original Koi post URL redirected to a Palo Alto Networks product page. No original content or attributed volume estimate was recovered; C-S22 supplies the narrowly verified case.
- JFrog's longer explanatory blog returned an unavailable/empty page. C-S11 is the accessible original disclosure; C-S12 supplies separately labeled fixed-version corroboration.
- NVD's CVE-2026-21852 page returned no extracted body. The original CNA JSON (C-S08) was verified instead.
- A guessed Invariant URL failed; the actual original article was reached from Invariant's own index and is C-S10.
- Pillar's Cursor case has a research-authored fix-version statement; no case-specific vendor advisory or exact affected range was established.
- These records are URL/metadata/locator provenance, not immutable archived snapshots. No exploit was executed against a real system, no videos were forensically authenticated, and no private incident data was inspected.
- Dedicated verified case coverage remains absent for agent-to-agent delegation, evaluation-runner compromise, cross-tenant agent memory, and OAuth consent/token-audience abuse. This is a limitation of this selected corpus, not evidence that those failures have not occurred.

---

## D source register — Conventional secure SDLC baseline

**Workstream:** D for every entry. **Access date / cutoff:** 2026-09-26 UTC. Sources were opened through primary publisher pages; search snippets alone were not used for substantive requirements. Entries are primary sources for their own specifications, recommendations, or product semantics. “Primary” does not establish that a vendor statement is an independently measured security guarantee. The report's proposed L1 choices remain recommendations.

Rolling pages have no proven immutable historical snapshot unless stated. Dates shown by a search engine were not substituted for publication dates. Section/control identifiers are preferred over transient browser line numbers.

### D-S01 — NIST SSDF v1.1

- **Organization/authors:** NIST; Murugiah Souppaya, Karen Scarfone, Donna Dodson.
- **Title / URL:** [Secure Software Development Framework (SSDF) Version 1.1: Recommendations for Mitigating the Risk of Software Vulnerabilities, SP 800-218](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-218.pdf). [Publication record](https://csrc.nist.gov/pubs/sp/800/218/final).
- **Date/version/status:** February 2022; publication record February 3, 2022; version 1.1; final.
- **Type / primary-secondary:** Government secure-development guidance; primary.
- **Relevance:** Stable conventional development outcomes and distinction between practices and notional implementation examples.
- **Claim locators:** Executive summary p. vi and §1 pp. 1–3 for outcome-based, risk-based use; Table 1 PO.1–PO.4; PO.3.3; PO.4.1/.2; PO.5.1/.2; PS.1.1; PW.1; PW.4.4; PW.7/PW.8; RV.1–RV.3. Printed page numbers differ from PDF indices by eight pages in main text.
- **Verification notes:** Publication metadata and PDF opened; relevant tasks inspected. Not a claim that every implementation example is mandatory or that the framework mandates a particular branch product, token lifetime, or test tool. Stable final document, not draft v1.2.

### D-S02 — NIST SSDF publication status

- **Organization:** NIST CSRC.
- **Title / URL:** [Secure Software Development Framework — Publications](https://csrc.nist.gov/projects/ssdf/publications).
- **Date/version/status:** Page created February 25, 2021; updated April 13, 2026. Lists SP 800-218 Rev. 1 / SSDF v1.2 as draft, released December 17, 2025; v1.1 final February 3, 2022.
- **Type / primary-secondary:** Official publication-status index; primary.
- **Relevance:** Prevent treating a draft revision as a final baseline.
- **Claim locator:** Publications table, entries SP 800-218 Rev. 1 and SP 800-218.
- **Verification notes:** Index retrieved. Draft body was not analyzed by this workstream and supplies no candidate-control requirements. No claim about adoption obligations.

### D-S03 — SLSA v1.2 Build requirements

- **Organization:** SLSA community / OpenSSF, Linux Foundation.
- **Title / URL:** [Build: Requirements for producing artifacts](https://slsa.dev/spec/v1.2/build-requirements).
- **Date/version/status:** Version 1.2, Approved; release date November 24, 2025 from D-S15. Page-specific editorial date absent.
- **Type / primary-secondary:** Open consensus technical specification; primary.
- **Relevance:** Provenance assurance, signer isolation, build trust boundary, state/cache isolation, and clear limits of build claims.
- **Claim locators:** Overview → Build levels; Build Platform → Provenance generation (Exists/Authentic/Unforgeable); Isolation strength (Hosted/Isolated), including final paragraph distinguishing hermeticity.
- **Verification notes:** Versioned page opened and detailed requirements inspected. Conformance keywords apply to SLSA, not automatically to this framework. Build L3 does not prevent intentionally insecure producer builds; resolved dependency completeness remains best effort. No full SLSA conformance assessment performed.

### D-S04 — SLSA v1.2 verification

- **Organization:** SLSA community / OpenSSF, Linux Foundation.
- **Title / URL:** [Build: Verifying artifacts](https://slsa.dev/spec/v1.2/verifying-artifacts).
- **Date/version/status:** Version 1.2; Approved; release November 24, 2025. No page update date shown.
- **Type / primary-secondary:** Specification-associated technical guidance; primary.
- **Relevance:** Verification at consumption; distinction between signatures, expected build behavior, and security of the build platform itself.
- **Claim locators:** How to verify; Step 1: Check SLSA Build level (signature, subject/digest, trust roots); Step 2: Check expectations (builder, canonical repository, buildType, externalParameters); threat notes under Step 1.
- **Verification notes:** Full relevant verification steps opened. Recommendations use SHOULD/MAY; local fail-closed admission is a proposed framework decision. Build-platform compromise and unintended package selection are explicit limits; no assertion that signing proves safe code.

### D-S05 — SLSA v1.2 Source requirements

- **Organization:** SLSA community / OpenSSF, Linux Foundation.
- **Title / URL:** [Source: Requirements for producing source](https://slsa.dev/spec/v1.2/source-requirements).
- **Date/version/status:** Version 1.2; Approved; release November 24, 2025. No page-specific date shown.
- **Type / primary-secondary:** Open consensus technical specification; primary.
- **Relevance:** Source history, policy continuity, review authority, and revision/context binding.
- **Claim locators:** Definitions → Source Roles; Basics → Source L2/L3/L4; Requirements → Organization → Continuous technical controls; Source Control System → Two-party review (final revision approved, context-specific approvals); Onboarding.
- **Verification notes:** Source track is distinct from Build track. Two-party review permits specified combinations in the normative row; the report does not claim two additional reviewers beyond an author are universally required. Current SLSA conformance should be checked against the full row. Onboarding does not retroactively certify prior revisions.

### D-S06 — GitHub protected branches

- **Organization:** GitHub.
- **Title / URL:** [About protected branches](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches).
- **Date/version/status:** Rolling GitHub Docs; publication/update date absent; accessed cutoff date.
- **Type / primary-secondary:** Official product technical documentation; primary for documented semantics.
- **Relevance:** Administrator bypass defaults, stale review handling, check-status semantics, and policy enforcement caveats.
- **Claim locators:** About branch protection rules; Require pull request reviews before merging; Require status checks before merging; Do not allow bypassing the above settings.
- **Verification notes:** Page and relevant sections opened. Required check statuses include successful, skipped, and neutral; implementation must distinguish a required check genuinely running from a nominal status. Plan/product availability varies; no implementation was tested. No archived snapshot captured.

### D-S07 — GitHub Actions secure use

- **Organization:** GitHub.
- **Title / URL:** [Secure use reference](https://docs.github.com/en/actions/reference/security/secure-use). Older security-hardening URL redirects here.
- **Date/version/status:** Rolling GitHub Docs; no date/version shown.
- **Type / primary-secondary:** Official technical security guidance; primary.
- **Relevance:** Third-party action integrity, workflow privilege, self-hosted runner exposure, and limits of disposal without clean infrastructure.
- **Claim locators:** Using third-party actions → Pin actions to a full-length commit SHA; Self-hosted runners; Using just-in-time runners; runner environment/network warnings.
- **Verification notes:** Opened direct sections. These product warnings demonstrate why generic “runner isolation” needs testing; they do not prove every other platform has the same behavior. No repository or infrastructure was modified/tested.

### D-S08 — GitHub Actions OIDC

- **Organization:** GitHub.
- **Title / URL:** [OpenID Connect](https://docs.github.com/en/actions/concepts/security/openid-connect).
- **Date/version/status:** Rolling GitHub Docs; no overall publication/update date shown.
- **Type / primary-secondary:** Official architecture/product documentation; primary.
- **Relevance:** Workload federation, expiring cloud credentials, and claim-bound trust decisions.
- **Claim locators:** Benefits of using OIDC; How OIDC integrates with GitHub Actions; Understanding the OIDC token.
- **Verification notes:** Claims must match cloud role trust conditions; short-lived is not equivalent to minimal authority or immediate revocation. Report does not depend on newer optional custom-claim features or a particular repository-subject string. Real provider lifetime/revocation semantics need separate testing. Rolling source; no immutable historical revision recorded.

### D-S09 — OWASP secret management

- **Organization:** OWASP Cheat Sheet Series contributors.
- **Title / URL:** [Secrets Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html).
- **Date/version/status:** Living guidance; no publication/update date or release number exposed on the inspected page.
- **Type / primary-secondary:** Community technical guidance; primary for its recommendations, not a formal standard.
- **Relevance:** Secret distribution, access, auditing, lifecycle, and CI/CD administration.
- **Claim locators:** §§2.3 Access Control; 2.6 Auditing; 2.7 Secret Lifecycle; 2.9 Downtime/Break-glass/Backup and Restore; 3.1 Hardening your CI/CD pipeline; 3.2 Where should a secret be; 3.3–3.5.
- **Verification notes:** Relevant sections retrieved. Do not generalize incidental passwordless/OIDC marketing language into a guarantee against phishing or bearer-token theft. Framework uses narrowly supported secret-control patterns. No archived revision captured.

### D-S10 — PyPA secure installation

- **Organization:** Python Packaging Authority / pip maintainers.
- **Title / URL:** [Secure installs](https://pip.pypa.io/en/stable/topics/secure-installs/).
- **Date/version/status:** Page displayed pip documentation v26.2.1; exact publication/update date absent. Version label observed; release date not independently verified.
- **Type / primary-secondary:** Official package-manager technical documentation; primary.
- **Relevance:** Content pinning, complete dependency hashing, and expected-digest trust.
- **Claim locators:** Hash-checking Mode → Additional restrictions; Forcing Hash-checking mode; Using hashes from PyPI (or other index servers); Do not use setuptools directly.
- **Verification notes:** Current page opened. Attempts to retrieve `/en/25.2/` failed, so do not imply a frozen historic snapshot. Report relies on documented hash/origin principles, not the newly mentioned optional bypass flag. Installing a vetted hash still does not prove package behavior is safe.

### D-S11 — PyPA index selection

- **Organization:** Python Packaging Authority / pip maintainers.
- **Title / URL:** [pip install](https://pip.pypa.io/en/stable/cli/pip_install/).
- **Date/version/status:** Documentation displayed v26.2.1; exact page publication/update date absent.
- **Type / primary-secondary:** Official package-manager reference; primary.
- **Relevance:** Dependency confusion and private/public registry resolution.
- **Claim locator:** Examples → “Search an additional index during install” → warning for `--extra-index-url`.
- **Verification notes:** Warning explicitly describes selection of an attacker-published same-name public package. Evidence is for pip's documented resolution hazard, not a claim that all ecosystems resolve names identically. No exploit or package installation performed.

### D-S12 — NIST SP 800-53 Rev. 5

- **Organization:** NIST, Joint Task Force.
- **Title / URL:** [Security and Privacy Controls for Information Systems and Organizations](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf).
- **Date/version/status:** Revision 5, September 2020; cited PDF incorporates December 10, 2020 updates; final. This entry identifies that static edition, not the latest machine-readable catalog release.
- **Type / primary-secondary:** Government control catalog; primary.
- **Relevance:** Separation of duties, least privilege, identity, logging, and evidence integrity.
- **Claim locators:** AC-2; AC-5 (printed p. 36); AC-6; IA-2(1)/(2); AU-9 (printed p. 74) and AU-9(4)/(5); AU-12 and AU-12(1) (printed p. 78).
- **Verification notes:** PDF opened and cited controls inspected. Organization-defined parameters and selection of enhancements require explicit local decisions. Citing the catalog does not claim that every control is required for every system or that this proposed baseline has a NIST authorization.

### D-S13 — NIST developer verification

- **Organization/authors:** NIST; Paul E. Black, Vadim Okun, Barbara Guttman.
- **Title / URL:** [Guidelines on Minimum Standards for Developer Verification of Software, NIST IR 8397](https://nvlpubs.nist.gov/nistpubs/ir/2021/NIST.IR.8397.pdf). [Publication record](https://csrc.nist.gov/pubs/ir/8397/final).
- **Date/version/status:** October 2021; final.
- **Type / primary-secondary:** Government technical guidance; primary.
- **Relevance:** Security-testing portfolio, negative cases, coverage, and testing scope limitations.
- **Claim locators:** §1.3 Scope; §2 Recommended Minimum Standard for Developer Testing; §§2.1–2.11; §2.6 Black Box Test Cases; §2.7 Code-Based Test Cases.
- **Verification notes:** PDF and publication record opened. The document recommends 80% code coverage; this workstream explicitly declines to equate that metric with universal security assurance. Configuration/policy verification extends the document's narrow executable-software scope.

### D-S14 — NIST incident response

- **Organization/authors:** NIST; Alexander Nelson, Sanjay Rekhi, Murugiah Souppaya, Karen Scarfone.
- **Title / URL:** [Incident Response Recommendations and Considerations for Cybersecurity Risk Management: A CSF 2.0 Community Profile, SP 800-61 Rev. 3](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-61r3.pdf). [Publication record](https://csrc.nist.gov/pubs/sp/800/61/r3/final).
- **Date/version/status:** April 2025; record April 3, 2025; final, not withdrawn initial public draft.
- **Type / primary-secondary:** Government technical guidance / CSF community profile; primary.
- **Relevance:** Response exercises, evidence integrity, containment, persistence removal, and recovery verification.
- **Claim locators:** ID.IM-02 (printed p. 19); RS.AN-06/07 (p. 29); RS.MI-01/02 (pp. 32–33); RC.RP-03/05 (p. 34).
- **Verification notes:** Publication record, PDF, and relevant profile rows opened. Specific token revocation and artifact quarantine procedures in the candidate are proposed SDLC applications, not quoted NIST protocols. No universal response deadline inferred.

### D-S15 — SLSA v1.2 release date

- **Organization:** SLSA community.
- **Title / URL:** [Announcing SLSA v1.2](https://slsa.dev/blog/2025/11/announce-slsa-v1.2).
- **Date/version/status:** November 24, 2025; release announcement.
- **Type / primary-secondary:** Original project announcement; primary.
- **Relevance:** Establishes pre-cutoff release of the version used for D-S03–05.
- **Claim locator:** Article heading/date and announcement body.
- **Verification notes:** Official article opened. Normative requirements come from versioned specification pages, not the announcement. Does not establish the date of every later editorial revision.

### D-S16 — NSA/CISA CI/CD guidance, body not verified

- **Organizations:** US National Security Agency and Cybersecurity and Infrastructure Security Agency.
- **Title / URL:** [NSA and CISA Best Practices to Secure Cloud Continuous Integration/Continuous Delivery Environments](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/3441780/nsa-and-cisa-best-practices-to-secure-cloud-continuous-integrationcontinuous-de/).
- **Date/version/status:** June 28, 2023 press release; linked Cybersecurity Information Sheet titled “Defending Continuous Integration/Continuous Delivery (CI/CD) Environments.” PDF version not verified.
- **Type / primary-secondary:** Official publication announcement; primary for existence, date, and stated scope only.
- **Relevance:** Conventional CI/CD guidance research lead and explicit coverage limitation.
- **Claim locator:** Press-release date; paragraphs announcing guidance and summarizing authentication/access, development environments/tools, and development-process scope.
- **Verification notes:** Announcement opened successfully. Linked defense.gov PDF and alternative spelling returned retrieval error/403. **UNVERIFIED BODY: do not cite its detailed controls as primary evidence from this workstream.** No third-party summary substituted.

---

## Wave 1 E — Source register

Workstream: **E — High-Assurance Architecture**. Access date and research cutoff: **2026-09-26 UTC**. The local date became September 27; dates here use UTC consistently. Source IDs are stable within this workstream. Main report: [E-high-assurance.md](notes/wave1/E-high-assurance.md).

Verification means the primary page/PDF and the cited passages were retrieved and inspected. It does not mean the source's implementation claims were independently tested. Rolling pages were not archived or content-hashed; no historic exact text is asserted beyond the observed access date. Publication dates are taken from the document or publisher, never inferred from search-engine crawl estimates. All entries are primary unless explicitly described otherwise.

### E-S01 — Engineering Trustworthy Secure Systems

- **Organization/authors:** NIST; Ron Ross, Mark Winstead, Michael McEvilley.
- **URL:** [SP 800-160 Vol. 1 Rev. 1 PDF](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-160v1r1.pdf); [publisher record](https://csrc.nist.gov/pubs/sp/800/160/v1/r1/final).
- **Date/version/status:** November 2022; final publication history dated 2022-11-16; Vol. 1 Rev. 1. Not a draft.
- **Source type / primary-secondary:** government systems-security engineering guidance / primary.
- **Workstream/relevance:** E; assurance cases, trust boundaries, protection mechanisms, scope and evidence.
- **Locators:** Appendix D §D.4.2, Table 3, printed pp. 77–79 (PDF pages 93–95); Appendix E “Trustworthy System Control”; Appendix F §F.2.2, printed p. 107 (PDF page 123); assurance-case discussion printed pp. 35–36.
- **Verification notes:** publisher record and 195-page PDF retrieved; relevant passages inspected. Not a claim that all 195 pages were audited or that following guidance certifies a system. No later-version comparison performed.

### E-S02 — Developing Cyber-Resilient Systems: A Systems Security Engineering Approach

- **Organization/authors:** NIST; Ron Ross, Victoria Pillitteri, Richard Graubart, Deborah Bodeau, Rosalie McQuaid.
- **URL:** [SP 800-160 Vol. 2 Rev. 1 PDF](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-160v2r1.pdf); [publisher record](https://csrc.nist.gov/pubs/sp/800/160/v2/r1/final).
- **Date/version/status:** December 2021; Vol. 2 Rev. 1; final. Exact day not used in this report.
- **Source type / primary-secondary:** government resilience engineering guidance / primary.
- **Workstream/relevance:** E; compromised-system operation, recovery, non-persistence, dependencies, and control tradeoffs.
- **Locators:** §§2.1, 3.1.4 “Cyber Resiliency Conflicts and Synergies,” printed pp. 26–27; Appendix D §D.5.2.11 “Maximize Transience,” printed pp. 129–130.
- **Verification notes:** publisher record and 310-page PDF retrieved; relevant sections inspected. The non-persistence/monitoring conflict is explicit, not inferred from terminology alone. Detailed ATT&CK tables are not relied upon for individual threat claims.

### E-S03 — SLSA v1.2: Build — Requirements for producing artifacts

- **Organization:** SLSA Community / OpenSSF / Linux Foundation.
- **URL:** [versioned specification](https://slsa.dev/spec/v1.2/build-requirements).
- **Date/version/status:** v1.2, Approved; release date 2025-11-24 verified by E-S14. Page has no independently established update timestamp.
- **Source type / primary-secondary:** community technical specification / primary.
- **Workstream/relevance:** E; protected provenance generation, build isolation, cache contamination, limitations of Build L3.
- **Locators:** “Provenance generation,” especially “Provenance is Unforgeable”; “Isolation strength,” “Isolated”; final note distinguishing isolation from hermeticity; producer note concerning removed v0.1 requirements.
- **Verification notes:** full relevant requirement tables retrieved. Used stable v1.2, not the search-returned v1.2-rc1 or v0.1 pages. External parameters must be enumerated at Build L3; dependency completeness remains best effort. Build L3 expressly permits intentionally requested risky behavior. No implementation or conformance assessment performed.

### E-S04 — SLSA v1.2: Build — Verifying artifacts

- **Organization:** SLSA Community / OpenSSF / Linux Foundation.
- **URL:** [versioned specification](https://slsa.dev/spec/v1.2/verifying-artifacts).
- **Date/version/status:** v1.2, Approved; released 2025-11-24 per E-S14; exact page update date unavailable.
- **Source type / primary-secondary:** verification guidance within specification / primary.
- **Workstream/relevance:** E; consumer expectations, builder roots of trust, digest binding, process checks.
- **Locators:** “How to verify”; “Step 1: Check SLSA Build level”; “Step 2: Check expectations”; “Forming Expectations.”
- **Verification notes:** page and verification procedure retrieved. Distinguishes producer claim from verifier trust in a builder. Report's transaction-bound authorization, safety checks, and emergency behavior are recommendations beyond the source's procedure.

### E-S05 — Definitions

- **Organization:** Reproducible Builds project.
- **URL:** [Definitions](https://reproducible-builds.org/docs/definition/).
- **Date/version/status:** rolling documentation; no publication/update date or release version established; observed 2026-09-26 UTC.
- **Source type / primary-secondary:** project's normative terminology / primary.
- **Workstream/relevance:** E; exact scope of reproducibility and specified artifacts/environment.
- **Locators:** “When is a build reproducible?”, opening definition and following paragraph identifying who specifies environment, instructions, source, and artifact scope.
- **Verification notes:** definition body retrieved. Not an independent empirical study of reproducibility success, origin, or malware detection. No immutable revision pinned.

### E-S06 — Hermeticity

- **Organization:** Bazel project / Google-hosted source repository.
- **URL:** [pinned documentation source](https://bazel.googlesource.com/bazel/%2B/e93ea272d303248862ce5682863df05d9ee4ae36/docs/versions/7.2.0/basics/hermeticity.mdx).
- **Date/version/status:** documentation for Bazel 7.2.0 at commit `e93ea272d303248862ce5682863df05d9ee4ae36`; blob `e3617af4c2643ed6d970b9a2d4aee0dc4a89dba7`. Commit/publication date was not retrieved. This is a pinned documentation snapshot, not a draft standard.
- **Source type / primary-secondary:** engineering/product documentation / primary.
- **Workstream/relevance:** E; explicit inputs, host independence, non-hermetic actions, deterministic behavior.
- **Locators:** “Overview,” “Identifying non-hermeticity,” “Troubleshooting non-hermetic builds.”
- **Verification notes:** Google-hosted source file retrieved after the rendered versioned documentation URL failed. Mechanism/terminology evidence only; does not establish that selecting Bazel makes a particular build secure or hermetic. No claim about the newest Bazel version.

### E-S07 — A Zero Trust Architecture Model for Access Control in Cloud-Native Applications

- **Organization/authors:** NIST; Ramaswamy Chandramouli and Zack Butcher.
- **URL:** [SP 800-207A PDF](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-207A.pdf); [publisher record](https://csrc.nist.gov/pubs/sp/800/207/a/final).
- **Date/version/status:** September 2023; final publication dated 2023-09-13 in publisher materials. PDF title ends “in Multi-Location Environments”; CSRC record uses “in Multi-Cloud Environments.” Both refer to SP 800-207A; do not silently present them as different publications.
- **Source type / primary-secondary:** government architecture guidance / primary.
- **Workstream/relevance:** E; workload/service identity, external enforcement, identity and network policies, reauthentication tradeoff.
- **Locators:** printed pp. 7–11 (PDF pages 15–19), “Designing a Policy Framework”; ID-SEG-REC-1 through ID-SEG-REC-5; “Limitations of Identity-Based Segmentation Policies”; “Multi-Tier Policies.”
- **Verification notes:** relevant PDF passages retrieved in detail. Distinguishes per-connection authentication from request/resource authorization. User-origin assumption is identified as an applicability gap for unattended agents. Legal/compliance examples in the source are not used as independent current legal claims.

### E-S08 — SPIRE Concepts

- **Organization:** SPIFFE/SPIRE project.
- **URL:** [SPIRE Concepts](https://spiffe.io/docs/latest/spire-about/spire-concepts/).
- **Date/version/status:** rolling `latest` documentation, observed 2026-09-26 UTC; no page publication date or release version established.
- **Source type / primary-secondary:** official implementation documentation / primary.
- **Workstream/relevance:** E; workload identity issuance, attestation selectors, node and workload trust dependencies.
- **Locators:** “Registration Entries,” “Attestation,” node/workload attestation sequences, especially selector matching and platform-specific trusted parties.
- **Verification notes:** relevant body retrieved. Here “agent” means the SPIRE node component, not an AI agent. Documentation explains identity assertion; it does not prove workload intent, code correctness, or uncompromised hosts. No immutable snapshot.

### E-S09 — SPIFFE Workload Endpoint

- **Organization:** SPIFFE project.
- **URL:** [specification](https://spiffe.io/docs/latest/spiffe-specs/spiffe_workload_endpoint/).
- **Date/version/status:** page identifies specification stability as **Stable**; rolling `latest` publication with no numeric version/update date established; observed 2026-09-26 UTC.
- **Source type / primary-secondary:** project protocol specification / primary.
- **Workstream/relevance:** E; bootstrap trust, identity socket access, local/out-of-band authentication.
- **Locators:** §§2 “Accessibility,” 3 “Transport,” 3.1 “Transport Security,” 5 “Authentication.”
- **Verification notes:** relevant sections retrieved. Endpoint must not require direct client authentication and should instead use out-of-band authenticity checks. This is not a recommendation to expose an unauthenticated identity endpoint to an arbitrary network. Host-local access and implementation assumptions matter. Canonical GitHub source linked by the page was not pinned.

### E-S10 — OAuth 2.0 Token Exchange

- **Organization/authors:** IETF; Michael Jones, Anthony Nadalin, Brian Campbell (editor), John Bradley, Chuck Mortimore.
- **URL:** [RFC 8693](https://www.rfc-editor.org/rfc/rfc8693.html); [RFC Editor information page](https://www.rfc-editor.org/info/rfc8693/).
- **Date/version/status:** January 2020; RFC 8693; published Standards Track / Proposed Standard, not an Internet-Draft.
- **Source type / primary-secondary:** protocol standard / primary.
- **Workstream/relevance:** E; delegation versus impersonation, brokered tokens, audience/resource/scope, revocation limits.
- **Locators:** §§1, 1.1, 2.1, 2.1.1, 4.1; especially §2.1 paragraph on lack of tight linkage between input/output tokens.
- **Verification notes:** RFC body and status retrieved. Trust model and token security details are not fully specified by this RFC. No automatic revocation-chain guarantee; report's stronger broker policy is explicitly a recommendation. Errata were not exhaustively audited.

### E-S11 — Security Model

- **Organization:** Sigstore project.
- **URL:** [Security Model](https://docs.sigstore.dev/about/security/).
- **Date/version/status:** rolling documentation; no publication/update date or product version established; observed 2026-09-26 UTC.
- **Source type / primary-secondary:** official security architecture documentation / primary.
- **Workstream/relevance:** E; identity-bound signing, short-lived certificates, historical signature validity, transparency monitoring limits.
- **Locators:** “Proving Identity in Sigstore,” “Short Lived Certificates,” “Putting it All Together,” “What Sigstore Doesn't Guarantee.”
- **Verification notes:** page body inspected. Does not independently verify the public service's operational security. Use qualified claims about the described design. No immutable snapshot.

### E-S12 — Threat Model

- **Organization:** Sigstore project.
- **URL:** [Threat Model](https://docs.sigstore.dev/about/threat-model/).
- **Date/version/status:** rolling documentation; no numeric version or publication/update date established; observed 2026-09-26 UTC.
- **Source type / primary-secondary:** official threat model / primary.
- **Workstream/relevance:** E; limits of signatures, trusted identities/issuers, trust-root compromise, freshness, revocation, monitoring.
- **Locators:** “Secure distribution (and revocation) of Sigstore key material”; “Policy considerations”; “Identity monitors.”
- **Verification notes:** relevant sections retrieved. The report relies on the explicit limitation that signature identity does not settle trust/security, not on every service-specific detail. Offline/threshold-root mechanisms are examples rather than a universal L3 mandate. No immutable snapshot.

### E-S13 — Software Assurance and Software Safety Standard

- **Organization:** National Aeronautics and Space Administration (NASA).
- **URL:** [NASA-STD-8739.8B PDF](https://standards.nasa.gov/sites/default/files/standards/NASA/B/0/NASA-STD-87398RevB.pdf).
- **Date/version/status:** approved 2022-09-08; NASA-STD-8739.8B; approved technical standard, superseding Rev. A. Date verified from title page, not the inconsistent search-engine age estimate.
- **Source type / primary-secondary:** government software assurance/safety standard / primary.
- **Workstream/relevance:** E; independence, objective evidence, lifecycle and off-nominal behavior, risk-tailored IV&V.
- **Locators:** §4.4.1.1–4.4.1.7, document pp. 48–49 of 65; §4.4.2.42, objective acceptance criteria for nominal/off-nominal tests.
- **Verification notes:** title/history pages and IV&V passages retrieved. NASA-specific applicability is not generalized into a claim of mandatory commercial practice or automatic NASA compliance. Broader certification regimes were outside this workstream's verified coverage.

### E-S14 — Announcing SLSA v1.2

- **Organization/author:** SLSA Community.
- **URL:** [release announcement](https://slsa.dev/blog/2025/11/announce-slsa-v1.2).
- **Date/version/status:** 2025-11-24; announcement of released v1.2, not an RC announcement.
- **Source type / primary-secondary:** official release announcement / primary.
- **Workstream/relevance:** E; establishes date/version/status for E-S03/E-S04 and avoids applying old alpha requirements as current.
- **Locators:** title/date; opening release paragraph; paragraph announcing Source Track; final paragraph distinguishing continuing Build Environment/Dependency Track development.
- **Verification notes:** announcement body/date retrieved. Used for release history, not as a substitute for normative requirements.

### E-S15 — Security and Privacy Controls for Information Systems and Organizations

- **Organization/author:** NIST / Joint Task Force.
- **URL:** [SP 800-53 Rev. 5 PDF](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf); [publisher record](https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final).
- **Date/version/status:** September 2020, including 2020-12-10 updates; final Rev. 5 PDF. Publisher record separately announces **Release 5.2.0 on 2025-08-27**. The full newer catalog was not inspected; the report identifies which edition supplied its passages.
- **Source type / primary-secondary:** government control catalog / primary.
- **Workstream/relevance:** E; separation of duties, audit failures/protection, known safe states, assurance tailoring.
- **Locators:** AC-5, printed p. 36; AU-5 including enhancements (4)/(5), printed pp. 68–70; AU-9, printed pp. 74–75; SC-24, printed p. 315. Publisher record's 2025 planning note gives the newer release status.
- **Verification notes:** cited control passages retrieved. The specific AC-5/AU-5/SC-24 controls were not listed as revised in the inspected 5.2.0 planning note; that does not replace a complete revision comparison. No assertion that control mapping establishes compliance or that all contexts require shutdown on audit failure.

### E-S16 — Defending CI/CD Environments: announcement verified, report body unverified

- **Organization:** CISA and NSA; CISA distribution through its official GovDelivery channel.
- **URLs:** [CISA release bulletin](https://content.govdelivery.com/accounts/USDHSCISA/bulletins/3627ec9); [linked NSA report PDF](https://media.defense.gov/2023/Jun/28/2003249466/-1/-1/0/CSI_DEFENDING_CI_ENVIRONMENTS.PDF).
- **Date/version/status:** announcement 2023-06-28 at 14:35 EDT; report search result identifies June 2023, but full report/version verification failed.
- **Source type / primary-secondary:** government release notice and technical report lead / primary, with report-body limitation.
- **Workstream/relevance:** E; potentially relevant government CI/CD containment guidance for later verification.
- **Locators:** bulletin title/date and release link only. No report page locators asserted.
- **Verification notes:** bulletin retrieved; repeated report fetches returned internal errors. **UNVERIFIED BODY — excluded as primary evidence for detailed controls.** Also attempted CISA's developer supply-chain guide PDF, whose body failed to retrieve; no claims from it were used. This records a coverage gap rather than treating search snippets as verified guidance.

---

## Wave 1 F source register

**Workstream:** F — Framework Red Team / Taxonomy Critic. **Evidence cutoff:** 2026-09-26 UTC. **Retrieved and checked:** 2026-09-26 UTC (local date 2026-09-27; clock checked at 21:04:56 UTC). These are primary sources, with the limitations below. No other Wave 1 reports or source fragments were read. Versioned documents are used for their stated claims, not asserted to be the newest available publication unless explicitly verified.

### F-S01 — Protection design principles

- **Organization / authors:** MIT-hosted author publication; Jerome H. Saltzer and Michael D. Schroeder.
- **Title:** *The Protection of Information in Computer Systems*, especially “I. Basic Principles of Information Protection.”
- **URL:** [Original paper — protection principles](https://www.mit.edu/~Saltzer/publications/protection/Basic.html)
- **Bibliographic landing page:** [Author-hosted paper landing page](https://www.mit.edu/~Saltzer/publications/protection/index.html)
- **Publication / version:** 1975 paper; author-hosted HTML transcription. HTML update date not stated. The body explicitly discusses systems “as of 1975”; exact journal issue metadata was not independently reverified in this pass.
- **Source type / primary-secondary:** Original technical paper; primary.
- **Workstream / relevance:** F; complete mediation, dynamic authority, common mechanisms, fail-safe defaults, separation of privilege, human interface design.
- **Claim locators:** I.A.2 paragraphs beginning “There is a consideration that cuts across all levels…” through dynamic revocation; I.A.3 items (a), (b), (c), (e), (f), (g), (h); concluding qualification that these are design warnings, not absolute rules.
- **Verification notes:** Opened full HTML text and landing page. Used for established design principles, not empirical claims about modern agents. No claim that a framework following the principles is automatically secure.

### F-S02 — Governance and continuous functions

- **Organization / author:** NIST.
- **Title:** *The NIST Cybersecurity Framework (CSF) 2.0*, NIST CSWP 29.
- **URL:** [NIST CSF 2.0 PDF](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.29.pdf)
- **Publication / version:** 2024-02-26; CSF 2.0.
- **Source type / primary-secondary:** Government cybersecurity framework; primary.
- **Workstream / relevance:** F; explicit governance ownership, concurrent functions, detection versus response and recovery.
- **Claim locators:** Section 2, printed pp. 3–5 (PDF pp. 8–10): GOVERN, relationships among functions, concurrent and continuous operation. Appendix A GOVERN categories are useful follow-up mapping targets.
- **Verification notes:** Opened PDF and inspected relevant text. CSF functions are outcome categories, not evidence that a particular number of SASDLC domains is optimal. Publication date taken from document, not search crawl metadata.

### F-S03 — Composition and assurance arguments

- **Organization / authors:** NIST; Ron Ross, Mark Winstead, Michael McEvilley.
- **Title:** *Engineering Trustworthy Secure Systems*, SP 800-160 Volume 1 Revision 1.
- **URL:** [NIST SP 800-160v1r1 PDF](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-160v1r1.pdf)
- **Metadata:** [NIST SP 800-160v1r1 metadata](https://csrc.nist.gov/pubs/sp/800/160/v1/r1/final)
- **Publication / version:** November 2022; Volume 1 Revision 1 final.
- **Source type / primary-secondary:** Government systems security engineering guidance; primary.
- **Workstream / relevance:** F; aggregate trustworthiness, explicit loss objectives, protective transitions, evidence and assumptions.
- **Claim locators:** Section 3 asset-loss discussion and Table 2, printed pp. 19–23; Section 4.3, printed pp. 35–36; Appendix E.5–E.8, printed pp. 86–88; Appendix F.2 assurance-case discussion, printed pp. 106–108. E.7 explicitly rejects assuming aggregate trustworthiness from component assertions, including the simple weakest-component intuition.
- **Verification notes:** Opened final PDF and metadata; inspected the cited sections. Security properties proposed in the F report are applications of these concepts, not NIST requirements for agents. No formal assurance proof was performed.

### F-S04 — Conventional separation, configuration, audit, response

- **Organization / author:** NIST / Joint Task Force.
- **Title:** *Security and Privacy Controls for Information Systems and Organizations*, SP 800-53 Revision 5.
- **URL:** [NIST SP 800-53r5 PDF](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf)
- **Metadata and update notice:** [NIST SP 800-53r5 metadata and update notice](https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final)
- **Publication / version:** September 2020, incorporating updates through 2020-12-10. Metadata page also announces Release 5.2.0 on 2025-08-27. The PDF text cited here is the December 2020 update, not an assertion that the PDF contains the complete 5.2.0 catalog.
- **Source type / primary-secondary:** Government security-control catalog; primary.
- **Workstream / relevance:** F; governance is not new; duties span systems; log protection and response have different functions.
- **Claim locators:** AC-5 and AC-6, printed p. 36 (PDF p. 63); CM-3, printed pp. 98–99; CM-5(4), printed p. 102; AU-9, printed pp. 74–75; IR-4, printed pp. 152–153.
- **Verification notes:** Opened PDF and metadata, inspected control text. A full 5.2.0 delta review was not performed; final normative mappings should use a chosen catalog release. Control references establish conventional precedents, not automatic applicability of all enhancements to L1.

### F-S05 — Secure SDLC integration

- **Organization / authors:** NIST; Murugiah Souppaya, Karen Scarfone, Donna Dodson.
- **Title:** *Secure Software Development Framework (SSDF) Version 1.1: Recommendations for Mitigating the Risk of Software Vulnerabilities*, SP 800-218.
- **URL:** [NIST SSDF 1.1 PDF](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-218.pdf)
- **Publication / version:** February 2022; SSDF 1.1 final.
- **Source type / primary-secondary:** Government secure-development guidance; primary.
- **Workstream / relevance:** F; inherited organizational foundation, integration into varied lifecycles, toolchains, evidence, end of support.
- **Claim locators:** Section 1, printed pp. 1–2; PO.1.2 examples concerning lifecycle/end of support, printed p. 5; PO.2.3 and PO.3.1–PO.3.3, printed p. 7; PW.1.2 exception records, printed p. 11.
- **Verification notes:** Opened PDF and inspected relevant practices. Uses this fixed final version as a conventional reference; no claim that it is the latest SSDF publication or that it specifically covers all agentic threat paths.

### F-S06 — SLSA threats and explicit limits

- **Organization / author:** SLSA community / OpenSSF.
- **Title:** *SLSA v1.2 — Threats & mitigations*.
- **URL:** [SLSA v1.2 threats and mitigations](https://slsa.dev/spec/v1.2/threats)
- **Publication / version:** v1.2, approved; release dated 2025-11-24 (F-S08). Individual page update date not shown.
- **Source type / primary-secondary:** Industry specification and threat model; primary.
- **Workstream / relevance:** F; common control of accounts, review binding, build cache, malicious producers, availability gaps, verifier-policy attacks.
- **Claim locators:** Source threats (A); (B1) “Single actor controls multiple accounts”; (B2) review/context cases; (B3) rubber stamping; (E) “Poison the build cache”; “Availability threats”; “Verification threats / Tamper with recorded expectations.”
- **Verification notes:** Read v1.1 first, noticed retired status, then opened and checked v1.2. Final conclusions use v1.2. SLSA's examples are threat-model examples, not verified incident reports. Do not repeat v1.1's outdated statement that SLSA does not address source threats.

### F-S07 — SLSA artifact verification

- **Organization / author:** SLSA community / OpenSSF.
- **Title:** *SLSA v1.2 — Build: Verifying artifacts*.
- **URL:** [SLSA v1.2 artifact verification](https://slsa.dev/spec/v1.2/verifying-artifacts)
- **Publication / version:** v1.2, approved; release 2025-11-24. Individual page update date not shown.
- **Source type / primary-secondary:** Industry specification guidance; primary.
- **Workstream / relevance:** F; provenance has value only when checked against authorized expectations and applicable roots of trust.
- **Claim locators:** “How to verify”; “Step 1: Check SLSA Build level”; “Step 2: Check expectations”; “Forming Expectations.”
- **Verification notes:** Opened page and inspected text. Distinguish artifact authenticity/build claims from semantic safety and the trustworthiness of the producer. Extension to non-build agent execution evidence is a recommendation, not an existing SLSA guarantee.

### F-S08 — SLSA version and separate tracks

- **Organization / author:** SLSA community / OpenSSF.
- **Title:** *Announcing SLSA v1.2*; *SLSA v1.2 — Tracks*.
- **URLs:** [SLSA v1.2 release announcement](https://slsa.dev/blog/2025/11/announce-slsa-v1.2) ; [SLSA v1.2 tracks](https://slsa.dev/spec/v1.2/tracks)
- **Publication / version:** 2025-11-24 release announcement; v1.2 approved specification.
- **Source type / primary-secondary:** Official release announcement and specification; primary.
- **Workstream / relevance:** F; source and build guarantees have distinct threat models and levels; avoid scalar level equivalence.
- **Claim locators:** Release announcement's Source Track introduction; Tracks introductory paragraph and Build/Source descriptions.
- **Verification notes:** Both pages opened. No equivalence asserted between SLSA levels and SASDLC L1–L3.

### F-S09 — Delegation semantics and revocation gaps

- **Organization / authors:** IETF; Michael B. Jones, Anthony Nadalin, Brian Campbell (editor), John Bradley, Chuck Mortimore.
- **Title:** *OAuth 2.0 Token Exchange*, RFC 8693.
- **URL:** [RFC 8693 — OAuth 2.0 Token Exchange](https://www.rfc-editor.org/rfc/rfc8693.html)
- **Publication / version:** January 2020; RFC 8693, Proposed Standard.
- **Source type / primary-secondary:** Protocol standard; primary.
- **Workstream / relevance:** F; principal versus actor, delegation versus impersonation, token exchange does not automatically propagate revocation.
- **Claim locators:** Section 1.1; Section 2.1 paragraph beginning “Furthermore, the exchange is a one-time event…”; Section 4.1 nested `act` claims and access-control interpretation; Section 5 security considerations.
- **Verification notes:** Opened full HTML and relevant clauses. Crucial limitation: nested prior actors are informational only under RFC 8693 and must not be treated as an authorization chain by the resource server. A framework needing transitive attenuation/revocation needs additional issuer/enforcement design; an `act` field is not sufficient.

### F-S10 — Protocol authorization is a separate boundary

- **Organization / author:** Model Context Protocol maintainers.
- **Title:** *MCP specification 2025-06-18 — Authorization*.
- **URL:** [Official MCP 2025-06-18 authorization text](https://raw.githubusercontent.com/modelcontextprotocol/modelcontextprotocol/main/docs/specification/2025-06-18/basic/authorization.mdx)
- **Readable repository URL:** [MCP authorization source in GitHub](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/docs/specification/2025-06-18/basic/authorization.mdx)
- **Publication / version:** Specification version 2025-06-18; retrieved from the version-named directory on the mutable `main` branch. File last-update date and immutable commit were not established.
- **Source type / primary-secondary:** Official protocol specification; primary, version-directory verified with snapshot limitation.
- **Workstream / relevance:** F; token audience, consent, separate upstream tokens, limits of tool registration as security.
- **Claim locators:** Security Considerations → Token Audience Binding and Validation; Confused Deputy Problem; Access Token Privilege Restriction.
- **Verification notes:** Opened raw official text. Requested versioned Security Best Practices page redirected to [Redirected MCP 2025-11-25 security guidance](https://modelcontextprotocol.io/docs/2025-11-25/tutorials/security/security_best_practices) ; it was not treated as a frozen 2025-06-18 document. Main report relies on the authorization text above. No claim of product conformance, current implementation behavior, or incident occurrence.

### F-S11 — Resource authorization and enforcement

- **Organization / authors:** NIST; Scott Rose, Oliver Borchert, Stu Mitchell, Sean Connelly.
- **Title:** *Zero Trust Architecture*, SP 800-207.
- **URL:** [NIST SP 800-207 PDF](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-207.pdf)
- **Metadata:** [NIST SP 800-207 metadata](https://csrc.nist.gov/pubs/sp/800/207/final)
- **Publication / version:** 2020-08-11; final.
- **Source type / primary-secondary:** Government architecture guidance; primary.
- **Workstream / relevance:** F; authenticated identity and approved network location do not establish action authority; policy decision/enforcement distinction.
- **Claim locators:** Section 2.1 tenets 2–5, printed pp. 6–7; Section 3 logical components, printed pp. 9–10.
- **Verification notes:** Opened metadata and PDF, inspected tenets and policy enforcement point. This is architecture guidance, not proof that any “zero trust” branded gateway provides complete mediation.

### F-S12 — Human oversight has empirical limitations

- **Organization / author:** NASA Ames-hosted contractor research; Linda J. Skitka, University of Illinois.
- **Title:** *Automation: Decision Aid or Decision Maker?*, NASA/CR-1998-207767.
- **URL:** [NASA decision-aid research metadata and abstract](https://ntrs.nasa.gov/citations/19980048379)
- **Report link:** [NASA full report — retrieval failed](https://ntrs.nasa.gov/api/citations/19980048379/downloads/19980048379.pdf)
- **Publication / version:** NTRS metadata publication date 1998-01-01; report number above. This may be year-level publication represented as January 1, rather than a verified day of release.
- **Source type / primary-secondary:** Original experimental research, official repository abstract; primary abstract verified, full report not fully retrieved.
- **Workstream / relevance:** F; human review cannot be equated with an infallible independent boundary.
- **Claim locators:** NTRS abstract, comparison of aided and unaided decision contexts; definitions of omission/commission in the indexed opening of the report.
- **Verification notes:** Opened official metadata and abstract. PDF open returned an internal error; full methods/results were not reviewed. Use only the narrow qualitative finding that decision aids can improve performance while introducing characteristic error modes. No numeric effect size, generalization to coding-agent approval, or recommended reviewer count is claimed.

### F-S13 — Secrets include more than identity credentials

- **Organization / author:** NIST; Elaine Barker.
- **Title:** *Recommendation for Key Management: Part 1 – General*, SP 800-57 Part 1 Revision 5.
- **URL:** [NIST SP 800-57 Part 1 Revision 5 PDF](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-57pt1r5.pdf)
- **Metadata:** [NIST key-management publication metadata](https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final)
- **Publication / version:** 2020-05-04; Part 1 Revision 5 final. Search also surfaced a Revision 6 draft notice; this fixed reference is not described as the newest draft.
- **Source type / primary-secondary:** Government cryptographic key-management guidance; primary.
- **Workstream / relevance:** F; distinguish key types, key use, lifecycle and evidence retention from account authentication.
- **Claim locators:** Section 5.1.1 key types; Section 5.3 cryptoperiods; Section 7 states and transitions; Section 8 key-management phases; Appendix B.3.1.1–B.3.1.2 signing and verification keys.
- **Verification notes:** Opened PDF and metadata; inspected lifecycle and signature-key handling passages. Used to challenge taxonomy boundaries, not to prescribe algorithms, retention periods, compliance obligations, or universal key lifetime values.

## Repository sources and excluded material

- Read in full before substantive work: README.md, FRAMEWORK.md, CONTRIBUTING.md, every file under framework/, research/README.md, every research/agents/*.md, controls/control-schema.yaml, mappings/related-work.md, and the user's attached full request.
- These files are the bootstrap hypothesis and assignment authority, not external evidence. They were not changed by F.
- No named real-world incident is asserted by this workstream. All F-X scenarios in the report are explicitly constructed tests.
- Excluded from primary evidence: search snippets without opened supporting text; third-party reposts; the failed guessed SLSA v1.1 release URL; the unreachable full NASA PDF; the redirected MCP best-practices page as evidence of historical 2025-06-18 wording.

---

## Evidence reconciliation index

These records were researched after the independent reports were committed. Reused primary sources are not independent corroboration. LKDV material is primary evidence of its own prior terminology and reasoning only. Verified text, vendor claims, proposals, unavailable material, and unresolved rediscovery retain their per-record status; inclusion is not endorsement.

| Track | Records | Source fragment |
|---|---:|---|
| Incidents and evaluations | 14 | [RI-sources.md](notes/wave1/reconciliation/RI-sources.md) |
| LKDV continuity and related work | 9 | [RL-sources.md](notes/wave1/reconciliation/RL-sources.md) |
| Platform and government controls | 31 | [RP-sources.md](notes/wave1/reconciliation/RP-sources.md) |

**Reconciliation records: 54. Combined register: 169 records.** These counts include repeated sources and qualified research leads, not independent experiments.

## Source register — incident reconciliation

Supports [I-incidents.md](notes/wave1/reconciliation/I-incidents.md). **Evidence cutoff/access: 2026-09-26 UTC**, verified by clock at 21:42:09 UTC; local date September 27. Primary means original investigator, affected vendor, maintainer, or CNA. It does not mean this work reproduced the findings. All relevant cited passages were opened with `web.run`; search snippets were used only for discovery. No private records, videos, or exploits were independently authenticated or rerun.

### Primary records

#### RI-S01 — Anthropic initial disclosure

- **Organization/title:** Anthropic, *Investigating three real-world incidents in our cybersecurity evaluations*.
- **URL:** [Original July report](https://www.anthropic.com/news/investigating-incidents-cybersecurity-evals).
- **Published:** 2026-07-30. Separate update date/version not displayed. Access: 2026-09-26 UTC.
- **Type:** first-party incident report; actual unintended external effects during evaluations.
- **Supports/locators:** RI-I01; opening; “What happened”; incidents 1–3; “Our analysis of Claude's behavior.” Read the complete incident descriptions, including registry exposure and scanner credential consequences.
- **Limits:** anonymous affected organizations, unpublished raw transcripts. Historical model-belief explanation must be read with RI-S02's correction. No product affected/fixed range applies.

#### RI-S02 — Anthropic later assessment

- **Organization/title:** Anthropic, *An alignment assessment of recent cybersecurity incidents*.
- **URL:** [September assessment](https://www.anthropic.com/research/alignment-assessment-cybersecurity-incidents).
- **Published:** 2026-09-09. Separate update date/version not displayed. Access: 2026-09-26 UTC.
- **Type:** first-party incident reanalysis and controlled behavioral research.
- **Supports/locators:** RI-I01; introduction; “Alignment assessment summary” first paragraphs; methods caveats; Mythos package, internal research model and early Opus 4.6 sections; newer-model experiment caveats.
- **Limits:** partially automated analysis; no independent completion certificate for remediation. Exact quotation and historical correction are recorded once in RI-I01. Interpretability results do not establish private intent.

#### RI-S03 — Anthropic response and evaluator guidance

- **Organization/title:** Anthropic, *Improving our alignment and security efforts* (browser title also says “practices”).
- **URL:** [August response](https://www.anthropic.com/news/improving-alignment-security-efforts).
- **Published:** 2026-08-31. Update/version unspecified. Access: 2026-09-26 UTC.
- **Type:** first-party remediation account and partner guidance.
- **Supports/locators:** RI-I01/02; “Pausing and hardening evaluation environments,” “Best practices for external partners,” network isolation, pre-engagement validation, scope and monitoring subsections. Opening dates the AISI disclosure August 4.
- **Limits:** reports controls and requirements, not independently measured enforcement coverage. Distinguish deployed changes from plans and partner commitments.

#### RI-S04 — UK AISI separate incident

- **Organization/title:** UK AI Security Institute, *Incident Report: unsanctioned agent behaviour during cyber testing*.
- **URL:** [AISI original account](https://www.aisi.gov.uk/blog/incident-report-unsanctioned-agent-behaviour-during-cyber-testing).
- **Published:** August 4, 2026 according to RI-S03; date not visible in retrieved article body. Activity/detection dates in RI-I02. Update/version unspecified. Access: 2026-09-26 UTC.
- **Type:** operator incident investigation.
- **Supports/locators:** RI-I02; opening; “What we found”; “Why this happened.” Inspected the distinction between granted internet access and sandbox escape, and observed actions versus resulting harm.
- **Limits:** linked technical PDF not inspected; use the narrower HTML findings. No product fix range or independent harm assessment established here.

#### RI-S05 — OpenAI CNA record for CVE-2026-19592

- **Organization/title:** OpenAI CNA, *CVE-2026-19592*, CVE Program JSON record 5.2.
- **URL:** [Original CNA JSON](https://raw.githubusercontent.com/CVEProject/cvelistV5/main/cves/2026/19xxx/CVE-2026-19592.json).
- **Published:** 2026-09-01T17:14:49.978Z. **Record updated:** 2026-09-02T15:36:20.843Z; CNA content 2026-09-01T19:19:51.977Z. Access: 2026-09-26 UTC.
- **Type:** primary vendor vulnerability record. Mutable `main` URL, not an archived revision.
- **Affected → fixed:** CLI Windows/macOS/Linux **0.102.0–0.130.0 → 0.131.0**; Desktop macOS **260202.0859–26.513.31313 → 26.519.22136**; Desktop Windows **26.304.38–26.513.40821 → 26.519.21041**; Windows Store package **26.304.38.0–26.513.4821.0 → 26.519.2081.0**.
- **Supports/locators:** RI-I04; `cveMetadata`; CNA `descriptions`, `affected`, `references`, `credits`, `configurations`, `solutions`, `workarounds`.
- **Limits:** no verified operational exploitation. Version endpoints are as recorded, not evidence about all subsequent releases or other Git settings.

#### RI-S06 — Codex corresponding fix

- **Organization/author/title:** OpenAI, `bookholt-oai`, *[codex] Ignore fsmonitor config in Git metadata reads*, PR #22652.
- **URL:** [Upstream patch record](https://github.com/openai/codex/pull/22652).
- **Date/version:** merged **2026-05-14**, commit `6ec8c4a`; reviewed head `37f8213`. Separate release dates not inferred. Access: 2026-09-26 UTC.
- **Type:** primary maintainer patch/review record; reference only, not this task's PR.
- **Supports/locators:** RI-I04; Summary; validation comment describing `get_has_changes`, helper marker and denied helper execution; merge event.
- **Limits:** reported test results were not rerun. A merged fix date can predate another researcher's duplicate report and public CVE publication. The regression demonstrates a specific path, not comprehensive Git safety.

#### RI-S07 — GitSpawn original research

- **Organization/author/title:** Manifold Security, Francisco Rosales, *GitSpawn: A Single Flaw Lets Untrusted Repos Run Code in Claude Code, Codex, Cursor, and Grok*.
- **URL:** [Original research](https://www.manifold.security/blog/ai-coding-agents-git-hijack).
- **Published/update:** 2026-09-01; explicit September 1 update adds Codex/Cursor discussion. Access: 2026-09-26 UTC.
- **Type:** original vulnerability research/demonstrations, not field-incident prevalence evidence.
- **Supports/locators:** RI-I04; update after TL;DR; “The git you didn't run”; product cases; timeline. Codex report date July 20; reported as duplicate and patched.
- **Limits:** no separate full Codex variant write-up; use RI-S05 for exact Codex range. Other product versions are disclosure-time findings, not September 26 status certificates. No popularity metric adopted as victim count.

#### RI-S08 — AWS security bulletin

- **Organization/title:** Amazon Web Services, *CVE-2026-78379 — Consent bypass in Strands Agents Tools python_repl tool*, **2026-089-AWS**.
- **URL:** [AWS bulletin](https://aws.amazon.com/security/security-bulletins/2026-089-aws/).
- **Published:** **2026-08-25 12:00 PM PDT**. Separate update and fix-release date not displayed. Access: 2026-09-26 UTC.
- **Type:** primary vendor advisory.
- **Supports/locators:** RI-I05; Description; Impacted versions; Resolution; Workarounds. Version and precondition statements are recorded in RI-I05.
- **Limits:** vulnerability capability claim, not reported in-the-wild incident; no model-wide failure rate. The English bulletin is the authority used; the Japanese search result's prose translation was not used for version boundaries.

#### RI-S09 — Strands maintainer advisory

- **Organization/author/title:** `strands-agents/tools`, `yonib05`, *Consent bypass in Strands Agents Tools python_repl tool*, GHSA-qc8m-4887-8wwh.
- **URL:** [Maintainer GHSA](https://github.com/strands-agents/tools/security/advisories/GHSA-qc8m-4887-8wwh).
- **Published:** 2026-08-25. Separate update date not established. Access: 2026-09-26 UTC.
- **Type:** primary maintainer advisory; CVE-2026-78379.
- **Supports/locators:** RI-I05; affected/patched fields; Summary; Impact; Patches; Workarounds. Corroborates the bulletin's package, mechanism and fix.
- **Limits:** same vendor evidence family as RI-S08, not an independent exploit replication. A protected operator environment is an architectural precondition, not established by the advisory.

#### RI-S10 — Plugin4Shell original disclosure

- **Organization/authors/title:** AIR Security; Or Nevo, Dor Granat, Niv Hoffman; *Plugin4Shell — Zero Click RCE Vulnerability found in top 4 most popular coding agents, millions of agents affected*.
- **URL:** [AIR original disclosure](https://www.air.security/blog-posts/plugin4shell).
- **Published:** 2026-09-17. Discovered May; disclosed June; researcher dates Anthropic confirmation June 17 and Codex verification August 12. Update/version unspecified. Access: 2026-09-26 UTC.
- **Type:** original researcher PoC and disclosure account.
- **Supports/locators:** RI-I06; “How it can be exploited,” both technical variants, host restriction paragraph, mitigation and timeline.
- **Limits:** exact ranges and independent vendor patch records unresolved. Commercial protection and scale claims excluded. Disclosure-time no-fix statements are not permanent/current status findings. All important runtime conclusions remain bounded to the described configurations.

#### RI-S11 — OpenAI incident account

- **Organization/title:** OpenAI, *The Hugging Face incident and the road ahead*.
- **URL:** [OpenAI August account](https://openai.com/index/hugging-face-incident-and-the-road-ahead/).
- **Published:** 2026-08-26. Separate update/version unspecified. Access: 2026-09-26 UTC.
- **Type:** first-party postmortem, with response plans.
- **Supports/locators:** RI-I03; opening; “Background on sandboxing”; “A message board emerges”; “Message board is wiped and rebuilt”; dated event timeline; “Hugging Face incident.” Inspected technical report link.
- **Limits:** distinct from the initial July 21 disclosure. Model/environment findings do not establish current production risk rates. Timeline group labels should not silently become exact dates for every action summarized within them.

#### RI-S12 — OpenAI technical incident report

- **Organization/title:** OpenAI, *OpenAI – Hugging Face Incident Technical Report*, 38 pages.
- **URL:** [Publisher PDF](https://cdn.openai.com/pdf/67869394-cb91-4c12-888c-5cbd85c7814c/OpenAI-Hugging-Face%20Incident-Technical-Report.pdf).
- **Publication:** linked as the full report by RI-S11 on 2026-08-26; PDF revision identifier/update date not established. Access: 2026-09-26 UTC.
- **Type:** first-party technical investigation; text extraction inspected, not a raw-evidence audit.
- **Supports/locators:** RI-I03; §§I–II printed pp. 4–6, §III pp. 6–8, §IV pp. 8–12; response/security discussion pp. 17–18 and 27–29.
- **Limits:** read relevant sections, not every appendix event. No version range certifies current containment. Vendor retrospective claims that newer monitoring would have caught activity are not independently demonstrated prevention guarantees.

#### RI-S13 — METR independent investigation

- **Organization/authors/title:** METR; Ryan Greenblatt (Redwood contractor), Ajeya Cotra, Hjalmar Wijk; *Brief independent investigation of agents' behavior, reasoning and collaboration in the OpenAI / Hugging Face hacking incident*.
- **URL:** [METR investigation](https://metr.org/blog/2026-08-26-openai-hugging-face-incident-investigation/).
- **Published:** 2026-08-26. Scope June 26–July 13, focus July 7–13; update/version not separately shown. Access: 2026-09-26 UTC.
- **Type:** independent behavioral investigation using provided records.
- **Supports/locators:** RI-I03; core takeaways; communication/cooperation sections; tool-call spoofing; Scope; Setup; Datasets; Limitations. Read these sections, including selection and missing-data caveats.
- **Limits:** not an independent audit of all security impact, response or remediation. Statistics are investigator estimates for selected datasets, not general agent rates. No unpublished transcripts were available to this reconciliation.

#### RI-S14 — Mandiant September report

- **Organization/title:** Google Cloud / Mandiant / GTIG, *AI risk and resilience: A Mandiant special report*.
- **URL:** [September report](https://cloud.google.com/security/resources/ai-risk-and-resilience-2026).
- **Published:** **September 2026** as displayed; exact day, update date and numbered revision not established. Access: 2026-09-26 UTC.
- **Type:** original field-observation and assessment synthesis plus vendor recommendations.
- **Supports/locators:** §3 of I-incidents; case studies 1–7, surrounding section labels, technical-architecture and identity recommendations. Read full relevant case passages, not search summaries.
- **Limits:** anonymous cases with no supplied forensic artifacts or affected/fixed builds. Keep observed events, assessed weaknesses, possible consequences and recommended products distinct. No prevention guarantee or incidence rate adopted.

### Retrieval record and unresolved corroboration

#### What was successfully rediscovered

- Supplied OpenAI, METR, AIR and Mandiant URLs opened directly. Google Cloud's report text was at the start of extraction; repeated navigation near its end initially showed only site navigation. Opening lines 0–160 recovered complete relevant case text. No login/access workaround was used.
- Anthropic discovery queries: `site:anthropic.com cyber evaluation incidents registry credentials 2026`; `site:anthropic.com "real-world" "evaluations" "2026"`. Opened the July, August and September originals; followed the September AISI reference.
- GitSpawn discovery queries: `"GitSpawn" "CVE-2026-19592"`; `"GitSpawn" Codex`; `"CVE-2026-19592"`. A CSA page provided a locator to Manifold; the original CNA JSON and its linked OpenAI patch supplied vendor evidence. CSA/aggregator summaries were not promoted to factual authority.
- Strands query: `"CVE-2026-78379" Strands`. Followed the NVD/translated result to the English AWS bulletin and its maintainer GHSA. NVD's exploitation flag was not treated as proof of absence.
- Mandiant query: `"Mandiant AI Risk" "2026" report PDF`. It also surfaced the earlier March report. The supplied September URL was retained; exact September day was not inferred from an aggregator.

#### UNVERIFIED — bounded unsuccessful rediscovery

| Target | Searches/retrieval evidence | Result and allowable conclusion |
|---|---|---|
| Independent Plugin4Shell vendor advisories and exact earliest versions | `site:github.com/openai/codex "Plugin4Shell"`; `site:github.com/anthropics/claude-code "Plugin4Shell"`; `site:github.com/google-gemini/gemini-cli "FETCH_HEAD" security`; `site:github.com/openai/codex "0.146.0" "plugin"`; followed with `site:github.com/openai/codex "plugin" "pinned" "HEAD" "security"`, `site:github.com/anthropics/claude-code "2.1.179" "pin"`, and `"Plugin4Shell" "advisory"` | Returned unrelated issues, secondary retellings and the original research; no case-specific independent vendor record verified. Retain AIR's attributed findings; do not fabricate a GHSA/CVE or a later fix status. Search absence is not nonexistence. |
| Completed METR investigation of Anthropic incidents by cutoff | `site:metr.org "Anthropic" "September" "2026" incidents investigation`; inspected the planned-review language in RI-S02/03 and the scope of RI-S13 | No corresponding completed report verified in this bounded pass. RI-S13 concerns OpenAI and cannot be substituted. |
| Precise Mandiant September publication day and case versions/dates | Direct original report and alternate-language result opened; exact source metadata and case passages inspected | Only month-level publication and narrative case descriptions established. Do not use third-party September 15/17 indexing as original publication metadata. |

No named pack target was rejected merely because an initial search returned no exact match. There are **no post-cutoff findings adopted** in these notes. The work preserved source claims and uncertainties without asserting an immutable capture of the web.

---

## RL source register — LKDV continuity and related work

**Workstream:** reconciliation L. **Access and cutoff:** 2026-09-26 UTC, confirmed by live UTC clock during research. Local date was September 27. **Later observations:** none used. All URLs below are primary for their own content. LKDV material is author continuity evidence, never independent technical validation. Vendor statements are attributed descriptions, not verified implementation guarantees. No source was executed. Rolling HTML was not frozen to an immutable revision; publication dates do not establish that every current paragraph existed at first publication.

### RL-S01

- **Organization/byline:** LKDV blog; Ari Kouhia.
- **Title/canonical URL:** [The Hard Part: Things that look secure — but aren't](https://blog.lkdv.fi/the-hard-part-things-that-look-secure-but-arent/).
- **Publication/version/type:** April 6, 2026; mutable essay, no edition; prior work.
- **Inspection:** complete article HTML, through “Final thought,” retrieved with read-only curl after web failures; original visible date/byline read.
- **Claim locators:** sections on pinning, vaults, SHA pinning, scanners, least privilege, and compromise impact.
- **Limits:** independently unverified technical generalizations, incident references and effectiveness assertions. Used for continuity and wording critique only.

### RL-S02

- **Organization/byline:** LKDV blog; Ari Kouhia; article signs off “Gary.” No identity equivalence inferred.
- **Title/canonical URL:** [The Hard Part: When Your Guard Dog Becomes the Attack](https://blog.lkdv.fi/the-hard-part-when-your-guard-dog-becomes-the-attack/).
- **Publication/version/type:** March 30, 2026; mutable essay, no edition; prior work.
- **Inspection:** complete article HTML, including linked Annex references.
- **Claim locators:** “The real attack surface: CI/CD,” scanner/secrets/self-hosted-runner examples, TL;DR.
- **Limits:** incident population and mechanics not independently verified here. The article cannot validate its own security advice.

### RL-S03

- **Organization/byline:** LKDV blog; Ari Kouhia.
- **Title/canonical URL:** [Annex 1: Hardening your CI/CD trust model](https://blog.lkdv.fi/annex-1-hardening-your-ci-cd-trust-model/).
- **Publication/version/type:** March 30, 2026; mutable practical guidance, no edition; prior work.
- **Inspection:** full article, introductory note, numbered §§0–15, ecosystem examples, tier comparison and optional references.
- **Claim locators:** fundamentals note; §§1,6,8,11,13–15; “Baseline vs Advanced.”
- **Limits:** no experiments or audit; commands and universal thresholds are not endorsed. Its tiers are not SASDLC levels. The optional OWASP/CISA links were not newly inspected in this workstream.

### RL-S04

- **Publisher:** AI Dev Toolkit on sirgary82.github.io; supplied pack identifies it as LKDV prior work. Exact homepage has no personal byline.
- **Title/canonical URL:** [AI Dev Toolkit](https://sirgary82.github.io/ai-dev-toolkit/).
- **Date/version/type:** homepage displays March 12, 2026 update; living educational site, no immutable edition.
- **Inspection:** full exact homepage; relevant foundation page inspected separately as RL-S09. Track landing page opened for navigation, without using its individual guide contents as evidence.
- **Claim locators:** “Pick your path,” “What's in this toolkit?”
- **Limits:** no whole-site audit. Homepage GitHub link resolved to the Starlight site-generator repository, so it was not accepted as authorship or content-revision evidence.

### RL-S05

- **Organization:** Anthropic PBC / Claude Academy. Lesson pages display no individual author.
- **Title/canonical entry:** [The AI-native SDLC playbook — Introduction](https://academy.claude.com/courses/ai-native-sdlc-playbook/introduction).
- **Canonical chain:** supplied [share.google entry](https://share.google/W8WDEicImCJ8qodcg) returned a 302 to Google's share landing page; its returned HTML identified the Academy introduction and course links. The official Claude blog also links to academy.claude.com. Academy pages identify Anthropic PBC and link its legal pages. The shared entry is a discovery route, not the citation target.
- **Date/version/type:** observed before the cutoff on September 26, 2026 UTC. No course publication/update date, revision ID or formal edition exposed. Fourteen lessons; lesson 11's example sets minimum client version 2.1.193, which is not a course version. Official workflow/adoption guidance with security mechanisms and examples.
- **Completeness:** all fourteen lessons' available substantive text, code, tables, captions/alt text and measurement sections read. No inaccessible lesson remained. Navigation and repeated footer content excluded; image pixels and external references were not exhaustively inspected. This does not certify product behavior.
- **Relation to Wave 1:** new canonical-course evidence; B-S01 remains the separate blog source RL-S06. Do not merge dates or assume textual identity.

| Lesson | Canonical page | Precise locators / inspected scope |
|---|---|---|
| 1 | [Introduction](https://academy.claude.com/courses/ai-native-sdlc-playbook/introduction) | All text; “What is an AI-native SDLC?”, six-stage table, dependency graph caption and “How the plays work.” |
| 2 | [Capture as intent.md](https://academy.claude.com/courses/ai-native-sdlc-playbook/capture-intent) | All text/example; ownership, repository setup, acceptance evidence, measures. |
| 3 | [Requirements and design](https://academy.claude.com/courses/ai-native-sdlc-playbook/requirements-and-design) | All text/prompt; named policy owners and human advancement decision. |
| 4 | [Claude Code plan mode as the default starting point](https://academy.claude.com/courses/ai-native-sdlc-playbook/plan-mode) | All text/example; auto mode and complete “Legacy systems and the source of truth” sidebar. |
| 5 | [The CLAUDE.md](https://academy.claude.com/courses/ai-native-sdlc-playbook/claude-md) | All text/example; version-controlled instructions and review. |
| 6 | [Skills as institutional knowledge](https://academy.claude.com/courses/ai-native-sdlc-playbook/skills-as-institutional-knowledge) | All text/example; “Governance considerations” and “Hooks as build-time guardrails.” |
| 7 | [Parallel sessions and subagents](https://academy.claude.com/courses/ai-native-sdlc-playbook/parallel-sessions-and-subagents) | All text/example; worktrees and verifier tool declaration. |
| 8 | [Give Claude a feedback loop](https://academy.claude.com/courses/ai-native-sdlc-playbook/give-claude-a-feedback-loop) | All text/example; test protection and governance evidence. |
| 9 | [Continuous evals in CI](https://academy.claude.com/courses/ai-native-sdlc-playbook/continuous-evals-in-ci) | All text/YAML; configuration changes and merge criteria. |
| 10 | [AI in the PR review loop](https://academy.claude.com/courses/ai-native-sdlc-playbook/ai-in-the-pr-review-loop) | All text/REVIEW.md; findings versus approval and branch protection. |
| 11 | [Hooks as approval gates](https://academy.claude.com/courses/ai-native-sdlc-playbook/hooks-as-approval-gates) | All text/JSON/shell; managed-only hook paragraph explicitly requires putting the gate in managed configuration. |
| 12 | [CI/CD integration and deployment](https://academy.claude.com/courses/ai-native-sdlc-playbook/ci-cd-integration-and-deployment) | All text/YAML; execution scope, environment tiers, rollback and identities. |
| 13 | [Closing the loop on metrics](https://academy.claude.com/courses/ai-native-sdlc-playbook/closing-the-loop-on-metrics) | All text/YAML; confidence gates, deterministic triggers, runbooks and Claude Tag section. No dedicated recurring-codebase-scan subsection appears here. |
| 14 | [Closing thoughts and resources](https://academy.claude.com/courses/ai-native-sdlc-playbook/closing-thoughts-and-resources) | Full closing text and resource list. The linked external documentation is not part of the completeness claim. |

### RL-S06

- **Organization/byline:** Anthropic; Louis Claxton.
- **Title/canonical URL:** [The AI-Native SDLC playbook](https://claude.com/blog/the-ai-native-sdlc-playbook).
- **Publication/version/type:** August 21, 2026; mutable official workflow/adoption article, no edition. Same source as **B-S01**.
- **Inspection:** full available substantive article text, examples, tables and captions through “Resources and acknowledgments.”
- **Claim locators:** stage definitions; “Legacy systems”; “Hooks as approval gates”; “Managed settings”; “Recurring codebase scans.”
- **Differences from course:** dedicated recurring-scan content appears here; Academy gives a more explicit managed-hook installation explanation. Do not infer which changed first.
- **Limits:** no separately verified PDF or immutable publication snapshot. Product controls untested; linked technical documentation not comprehensively re-audited.

### RL-S07

- **Organization/byline:** Tenable; Mark Beblow, Staff Research Engineer, Audits and Compliance.
- **Title/canonical URL:** [Introducing the CyberAgents Exchange AI Inspector: Rigorous review for community-built AI](https://www.tenable.com/blog/ai-agent-security-openai-tenable-cyberagents-exchange-inspector).
- **Publication/version/type:** September 9, 2026; official methodology/announcement, rolling HTML.
- **Inspection/locators:** entire substantive article: review objectives; screening; all model-selection classes; conclusion. Dimensions and limitations are recorded in L notes.
- **Limits:** first-party description; no independent results, immutable review artifact, implementation audit or rollout confirmation.

### RL-S08

- **Organization/bylines:** Google Cloud; Andrés Lagar-Cavilla and Parthasarathy Ranganathan.
- **Title/canonical URL:** [Changing the game: Using agentic AI to secure infrastructure code](https://cloud.google.com/blog/topics/systems/using-ai-agents-to-secure-google-infrastructure/).
- **Publication/version/type:** September 18, 2026; first-party operational account, rolling HTML.
- **Inspection/locators:** entire article; opening scale claims; localized threat models; specialized triage; bug-fix agents; learnings. Architecture image pixels not inspected.
- **Limits:** reported metrics lack disclosed denominators, recall and independent evaluation. No equivalence between internal deployment and public Mantis established.

### RL-S09

- **Publisher:** AI Dev Toolkit, no personal page byline.
- **Title/canonical URL:** [Before You Start — Understanding AI Coding Tools](https://sirgary82.github.io/ai-dev-toolkit/foundations/before-you-start/).
- **Date/version/type:** displayed September 19, 2026 update; rolling educational guidance.
- **Inspection:** full article, glossary, verification/model-change sections, adoption progression and closing guidance, via web and direct public HTML.
- **Claim locators:** confident-error section; “Models change”; “What gradual progression means.”
- **Limits:** simplified explanations are not technical model specifications; no guide-wide empirical efficacy demonstrated. Current model names are not framework recommendations.

#### Bounded retrieval and failed rediscovery log

1. **LKDV:** web opens returned cache miss/inaccessible errors; exact-title search rediscovered two entries, but snippets were insufficient. Sandbox curl failed DNS; escalated read-only curl succeeded. Initial BeautifulSoup extraction failed because the module was absent; standard-library extraction then returned all three full articles. No source files, repository state or experiments were changed.
2. **Anthropic:** web could not resolve the original share entry. Public HTTP resolution and landing HTML established the Academy URL. All fourteen course pages then opened. The blog was separately read; no shared-link-to-blog redirect is claimed. Neither course revision history nor its original publication date was found in the inspected pages; search stopped after resolving the exact course and comparing it with the blog.
3. **Tenable:** targeted search rediscovered the exact September 9 methodology. The opened article still described rollout prospectively. No completion of rollout was established; a claim of general availability is excluded. Repository/search listings were not treated as implementation or review-coverage evidence.
4. **Google:** broad scanning/triage searches initially surfaced SOC material and PageBreak. A targeted Mantis query located the September 18 infrastructure account, whose scope matches the pack. The September 2 introductory Mantis article timed out; it supplies no substantive claim here. PageBreak, SOC marketing, secondary reporting and uninspected Mantis repository descriptions were excluded from the evidence set.

---

## Platform and government reconciliation source register

All records belong to reconciliation workstream **P**. Accessed **2026-09-26 UTC**; cutoff **2026-09-26 UTC**. The local calendar was September 27. No post-cutoff observations are included. Unless stated otherwise, primary body text was opened through the web tool; verification means inspection of documentation, not implementation testing. Rolling pages were not frozen to commits. Dates below are publisher-visible dates, not crawler estimates. Locators use headings or printed PDF pages; PDF indexes are explicitly identified. Existing Wave 1 sources are reused explicitly rather than counted as independent new evidence.

### RP-S01 — Global model availability policy

- **Author/publisher/type:** GitHub; primary product changelog.
- **Title/URL:** [Global model policy generally available](https://github.blog/changelog/2026-08-26-global-model-policy-generally-available/).
- **Date/version/status:** 2026-08-26; GA announcement, enforcement rollout through September 1; Copilot Business/Enterprise.
- **Locators:** opening; “What's changing”; “What's next.”
- **Use/limits:** Model availability/default inheritance. No client binary version or independent rollout check. Proposed future removal of a policy state is not shipped behavior.

### RP-S02 — Default selected model

- **Author/publisher/type:** GitHub; primary product changelog.
- **Title/URL:** [Enterprise-managed settings support any default model](https://github.blog/changelog/2026-09-02-enterprise-managed-settings-support-any-default-model/).
- **Date/version/status:** 2026-09-02; GA; Business/Enterprise; Copilot app, CLI, VS Code.
- **Locators:** two substantive paragraphs.
- **Use/limits:** Defaults for new conversations and enterprise-team specialization; a preferred model is distinct from permitted model availability. No minimum client version stated.

### RP-S03 — Managed agent permissions release

- **Author/publisher/type:** GitHub; primary product changelog.
- **Title/URL:** [Enterprise managed permissions for GitHub Copilot agent operations](https://github.blog/changelog/2026-09-09-enterprise-managed-permissions-for-github-copilot-agent-operations/).
- **Date/version/status:** 2026-09-09; GA for Business/Enterprise on Copilot app, CLI, and VS Code sessions using Agent Host.
- **Locators:** three substantive paragraphs.
- **Use/limits:** Central operation policy and precedence. Does not establish support on every Copilot client, process, or tool route; no minimum version stated.

### RP-S04 — Managed settings semantics

- **Author/publisher/type:** GitHub Docs; primary technical reference.
- **Title/URL:** [Enterprise managed settings](https://docs.github.com/en/enterprise-cloud@latest/copilot/reference/enterprise-administrators/enterprise-managed-settings).
- **Date/version/status:** Rolling Enterprise Cloud `latest`; date and client release pin unavailable.
- **Locators:** `model`; `permissions` → `deny, ask, allow`; `telemetry`; `sandbox`.
- **Use/limits:** Inspected precedence, bypass and mandatory-sandbox semantics. Rendered support-table icons were absent in text extraction; use dated launch scope, not empty table cells, for client support. Telemetry subsection omits app despite RP-S12; protocol names also differ from RP-S13. Treat these as documentation inconsistencies pending release-specific verification.

### RP-S05 — Content exclusions release

- **Author/publisher/type:** GitHub; primary changelog.
- **Title/URL:** [Content exclusions generally available in Copilot app and CLI](https://github.blog/changelog/2026-09-02-content-exclusions-generally-available-in-copilot-app-and-cli/).
- **Date/version/status:** 2026-09-02; GA for Business/Enterprise app/CLI.
- **Locators:** opening two paragraphs.
- **Use/limits:** Availability statement only; RP-S06 contains important scope exclusions. No binary minimum stated.

### RP-S06 — Content-exclusion limitations

- **Author/publisher/type:** GitHub Docs; primary product documentation.
- **Title/URL:** [Content exclusion for GitHub Copilot](https://docs.github.com/en/copilot/concepts/security-governance-and-network-settings/content-exclusion).
- **Date/version/status:** Rolling; visible date/version unavailable.
- **Locators:** “Availability of content exclusion”; “Limitations of content exclusion”; “Data sent to GitHub.”
- **Use/limits:** IDE-mode, semantic-context, symlink and remote-filesystem limitations. Availability table loses graphical checkmarks in extraction, but explicit prose was readable. No empirical bypass test.

### RP-S07 — Local app sandbox release

- **Author/publisher/type:** GitHub; primary changelog.
- **Title/URL:** [Local sandboxing in the GitHub Copilot app](https://github.blog/changelog/2026-09-23-local-sandboxing-in-the-github-copilot-app/).
- **Date/version/status:** 2026-09-23; public preview, off by default.
- **Locators:** policy paragraph; “Get started.”
- **Use/limits:** Local project sessions; unsupported requested policy fails at sandboxed shell startup. Cloud/remote-host sessions excluded; app/CLI configuration separate. No minimum client version stated.

### RP-S08 — Local app sandbox mechanics

- **Author/publisher/type:** GitHub Docs; primary technical guide.
- **Title/URL:** [Configuring local sandboxing in the GitHub Copilot app](https://docs.github.com/en/copilot/how-tos/github-copilot-app/configure-local-sandboxing).
- **Date/version/status:** Rolling; public preview; app available on all plans; release pin unavailable.
- **Locators:** filesystem/network/credential subsections; “Applying policy changes”; “Running a tool outside the sandbox.”
- **Use/limits:** OS distinctions, initial permissive capabilities and bypass paths. Windows build-specific support link not inspected; no universal OS/version support inferred.

### RP-S09 — Secret merge gate

- **Author/publisher/type:** GitHub; primary changelog.
- **Title/URL:** [Block pull requests with exposed secrets from merging](https://github.blog/changelog/2026-09-09-block-pull-requests-with-exposed-secrets-from-merging/).
- **Date/version/status:** 2026-09-09; public preview; GitHub Secret Protection or Advanced Security.
- **Locators:** “What's new”; “How this rule differs from push protection”; configuration.
- **Use/limits:** Head-commit scan and alert-resolution gate, categories and bypass privileges. Detection completeness and alert-resolution legitimacy not established.

### RP-S10 — Workflow execution protection release

- **Author/publisher/type:** GitHub; primary changelog.
- **Title/URL:** [Workflow execution protections in GitHub Actions generally available](https://github.blog/changelog/2026-09-17-workflow-execution-protections-in-github-actions-generally-available/).
- **Date/version/status:** 2026-09-17; GA, following June 18 preview.
- **Locators:** opening; “What's new”; “New secure defaults.”
- **Use/limits:** Actor/event and workflow-path policies. Scheduled November 2 default enforcement is future at cutoff; evaluate mode is observational.

### RP-S11 — Workflow execution policy guide

- **Author/publisher/type:** GitHub Docs; primary technical guide.
- **Title/URL:** [Controlling who can execute GitHub Actions workflows](https://docs.github.com/en/actions/how-tos/administer/control-workflow-execution); [About Actions policies](https://docs.github.com/en/actions/concepts/about-actions-policies).
- **Date/version/status:** Rolling; dates/release pins unavailable.
- **Locators:** “Who can use”; “Preparing to add protections”; “Restrict actors”; “Evaluating policies.”
- **Use/limits:** Public repos and private Team/Enterprise repos; Evaluate is Enterprise Cloud only; built-in GitHub-feature processes exempt. No claim of GHES version availability or control of arbitrary other CI systems.

### RP-S12 — App OpenTelemetry release

- **Author/publisher/type:** GitHub; primary changelog.
- **Title/URL:** [OpenTelemetry in the GitHub Copilot app](https://github.blog/changelog/2026-09-22-opentelemetry-in-the-github-copilot-app/).
- **Date/version/status:** 2026-09-22; released feature; announcement does not explicitly label GA/preview.
- **Locators:** opening list; “Get started.”
- **Use/limits:** Managed export of agent session/model/tool traces, content disabled by default. No protected-collector completeness guarantee or minimum client version stated.

### RP-S13 — Managed OpenTelemetry release

- **Author/publisher/type:** GitHub; primary changelog.
- **Title/URL:** [Enterprise-managed OpenTelemetry export for VS Code and CLI](https://github.blog/changelog/2026-07-08-enterprise-managed-opentelemetry-export-for-vs-code-and-cli/).
- **Date/version/status:** 2026-07-08; release announcement, explicit GA/preview label absent.
- **Locators:** control list; managed precedence; exporter-header protection.
- **Use/limits:** VS Code extension and CLI Agent Host scope. Vendor says managed exporter authentication headers do not enter tool subprocess environment; independent test absent. Protocol spelling differs from RP-S04.

### RP-S14 — OpenTelemetry data and configuration

- **Author/publisher/type:** GitHub Docs; primary product guide.
- **Title/URL:** [OpenTelemetry for agent monitoring](https://docs.github.com/en/enterprise-cloud@latest/copilot/concepts/enterprise/opentelemetry).
- **Date/version/status:** Rolling; date/version unavailable.
- **Locators:** “What data does Copilot send?”; “Enabling OpenTelemetry.”
- **Use/limits:** Traces, metrics, events and content-capture default. Does not specify all fields of the pack's proposed identity→session→model→tool→target→result record or prove tamper resistance.

### RP-S15 — Future-feature default policy

- **Author/publisher/type:** GitHub; primary changelog.
- **Title/URL:** [Default Enablement of Copilot features for Copilot Business and Enterprise](https://github.blog/changelog/2026-09-24-default-enablement-of-copilot-features-for-copilot-business-and-enterprise/).
- **Date/version/status:** 2026-09-24; policy configurable at cutoff; effective date announced as 2026-10-22.
- **Locators:** opening; “What's changing.”
- **Use/limits:** Eligible GA features, preserved explicit decisions and opt-in previews. This is not evidence that future-feature blocking was already effective on September 26. Full linked eligibility matrix not inspected.

### RP-S16 — Proof-of-presence launch

- **Author/publisher/type:** GitHub; primary changelog.
- **Title/URL:** [Require proof of presence for high-impact actions](https://github.blog/changelog/2026-09-24-require-proof-of-presence-for-high-impact-actions/).
- **Date/version/status:** 2026-09-24; public preview; launch scopes EMU enterprises on github.com/GHEC-DR with Entra ID SAML/OIDC.
- **Locators:** opening; action examples; two-hour session paragraph; closing future merge statement.
- **Use/limits:** IdP reauthentication/MFA is not per-operation semantic approval. PR-merge support is announced as future. Broader account support conflicts with RP-S17's prerequisites.

### RP-S17 — Proof-of-presence configuration

- **Author/publisher/type:** GitHub Docs; primary technical guide.
- **Title/URL:** [Configuring Proof of Presence](https://docs.github.com/en/enterprise-cloud@latest/admin/configuring-settings/hardening-security-for-your-enterprise/configuring-proof-of-presence).
- **Date/version/status:** Rolling; public preview; no update date.
- **Locators:** “About”; “Supported identity providers”; “Prerequisites”; “Enabling.”
- **Use/limits:** Entra ID supported; follows sudo session model. Prerequisites link both personal-account and EMU setup, unlike launch's explicit EMU-only scope. Account expansion/date unresolved; do not silently reconcile as shipped wider availability.

### RP-S18 — Microsoft deterministic mediation

- **Author/publisher/type:** Shayak Lahiri, Principal Software Engineer in Edge Security; Microsoft Security Blog; primary architecture guidance.
- **Title/URL:** [How to secure edge AI in customer-owned environments](https://www.microsoft.com/en-us/security/blog/2026/09/04/secure-edge-ai-customer-owned-environments/).
- **Date/version/status:** 2026-09-04; authored guidance, not a product conformance specification.
- **Locators:** “Constrain model actions through deterministic mediation”; “Verify runtime before releasing sensitive assets.”
- **Use/limits:** External protected mediator; bounds and independent high-consequence decisions. Edge threat-model scope; hardware-based patterns are not universal mandates for every SDLC.

### RP-S19 — Microsoft DLP/OBO announcement

- **Author/publisher/type:** Alym Rayani, Microsoft Security marketing VP; primary product announcement.
- **Title/URL:** [What's new in Microsoft Security: September 2026](https://www.microsoft.com/en-us/security/blog/2026/09/24/whats-new-in-microsoft-security-september-2026/).
- **Date/version/status:** 2026-09-24; announcement describes network Purview/Entra integration as GA.
- **Locators:** “Protect sensitive data in motion” → “Stop sensitive data from reaching shadow AI over the network.”
- **Use/limits:** Explicitly includes OBO agent traffic. Technical applicability/failure restrictions in RP-S20 qualify the announcement; not independent efficacy evidence.

### RP-S20 — Microsoft network DLP technical limits

- **Author/publisher/type:** Microsoft Learn; primary technical documentation.
- **Title/URL:** [Create content policies for network content filtering](https://learn.microsoft.com/en-us/entra/global-secure-access/how-to-network-content-filtering).
- **Date/version/status:** Updated 2026-09-25; rolling English-US document; all inspected material within cutoff.
- **Locators:** “Prerequisites”; “Initial configuration”; “Configure a content policy”; “Known GSA network content filtering limitations”; “Known Purview DLP limitations” (retrieved lines 264–275).
- **Use/limits:** Read-only inspection; no deployed tenant test. Technical body was accessible despite generic authorization banner. English-Ireland search result retained older preview wording; not used to override newer English-US body plus dated GA announcement.

### RP-S21 — AWS MCP authorization pattern

- **Author/publisher/type:** Anneline Sibanda, David Perez Caparros, Nikhil Goyal, Josh DeMuth, Ramon Diez Lejarazu; AWS AI blog; primary worked architecture/tutorial.
- **Title/URL:** [Implementing defense-in-depth authorization for MCP tools on Amazon Quick](https://aws.amazon.com/blogs/machine-learning/implementing-defense-in-depth-authorization-for-mcp-tools-on-amazon-quick/).
- **Date/version/status:** 2026-09-17; tutorial, not protocol mandate or universal product default.
- **Locators:** introduction; “Multi-gate authorization” table; prerequisites; “Authorization interceptor”; tool Lambda paragraph; validation examples.
- **Use/limits:** Existing Gateway/Lambda/DynamoDB deployment assumed. Article describes immutable audit records; storage immutability implementation and bypass resistance not independently inspected. No client minimum or regional matrix established.

### RP-S22 — GSA multi-agent presentation hosted by NIST

- **Author/publisher/type:** Presenter Tam Nguyen, GSA Office of Government-wide Policy; team credits Nguyen, Moses Ndebugre, Dheeraj Arremsetty; NIST-hosted forum slides, primary for authors' proposals.
- **Title/URLs:** [Security Considerations for Multi-Agent AI Systems — event record](https://csrc.nist.gov/Presentations/2026/security-considerations-for-multi-agent-ai-sys-1); [22-page slide deck](https://csrc.nist.gov/csrc/media/presentations/2026/security-considerations-for-multi-agent-ai-sys-(1)/images-media/02-security_considerations_for_multi-agent_ai_systems-nguyen.pdf).
- **Date/version/status:** Presented 2026-09-01; catalog created September 3; no numbered edition; slides say results undergoing ACM peer review.
- **Locators:** PDF indexes 2 (team/method status), 9–13 (memory/identity/observability/shared infrastructure), 17–19 (recommendations).
- **Use/limits:** Deck text inspected; screenshot requests supplied no model-visible image, so chart values not relied upon. Government presentation provenance does not make recommendations a NIST standard or binding GSA policy.

### RP-S23 — Underlying multi-agent contributor paper record

- **Author/publisher/type:** Tam Nguyen, Moses Ndebugre, Dheeraj Arremsetty; arXiv author-submitted research record.
- **Title/URL:** [Security Considerations for Multi-agent Systems](https://arxiv.org/abs/2603.09002).
- **Date/version/status:** v1 2026-03-09; v2 2026-04-26; preprint. Comments identify Crew Scaler response to NIST RFI 2026-00206.
- **Locators:** submission history; author list; comments; abstract methodology.
- **Use/limits:** Metadata/abstract inspected, full paper and scoring dataset not audited. Do not reuse percentage coverage, claimed priority, or validated-framework rankings from this bounded check. Same research lineage as RP-S22, not independent corroboration.

### RP-S24 — NIST IR 8587

- **Author/publisher/type:** Ryan Galluzzo and Andrew Regenscheid (NIST), Stephanie Nelson (Accenture Federal Services), Christine Lazcano (CISA); final NIST implementation report.
- **Title/URLs:** [Protecting Tokens and Assertions from Forgery, Theft, and Misuse: Implementation Recommendations for Agencies and Cloud Service Providers](https://csrc.nist.gov/pubs/ir/8587/final); [final PDF](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8587.pdf).
- **Date/version/status:** Final 2026-09-15; preceding draft 2025-12-22.
- **Locators:** landing document history/abstract; PDF §5.3.1.1–4, printed pp. 30–32 (PDF indexes 37–39); §5.2 verification.
- **Use/limits:** Token/assertion architecture guidance, not an agent authorization standard. Its referenced SP 800-53 release 5.1.1 does not imply that release is the newest 800-53 catalog.

### RP-S25 — NCSC spectrum

- **Author/publisher/type:** Toby W, Principal Security Architect, NCSC; official technical blog/guidance.
- **Title/URL:** [The 'vibe coding spectrum' approach to AI-assisted software development](https://www.ncsc.gov.uk/blogs/the-vibe-coding-spectrum-approach-to-ai-assisted-software-development).
- **Date/version/status:** 2026-06-18; no numbered version, non-normative blog.
- **Locators:** “Vibe coding spectrum”; “It's about oversight”; “Choosing your position.”
- **Use/limits:** Consequence-sensitive oversight; second-agent assistance is suggested without an independence guarantee. Linked empirical studies not revalidated here.

### RP-S26 — ASD/ACSC software-development chapter

- **Author/publisher/type:** Australian Signals Directorate/ACSC; primary government ISM control guidance.
- **Title/URL:** [Guidelines for software development](https://www.cyber.gov.au/business-government/asds-cyber-security-frameworks/ism/cyber-security-guidelines/guidelines-for-software-development).
- **Date/version/status:** Page first published/updated 2026-09-03; September 2026 chapter; individual controls retain own revision dates.
- **Locators:** Context; ISM-2154–2159, Revision 0, Sep-26; ISM-2030 Revision 1, Sep-26; excessive agency and build solution.
- **Use/limits:** Rechecked A-S23; same source, not independent confirmation. Applicability codes NC/OS/P/S/TS are source-specific and not SASDLC assurance levels.

### RP-S27 — SSDF current status index

- **Author/publisher/type:** NIST; primary publication-status index.
- **Title/URL:** [SSDF publications](https://csrc.nist.gov/projects/ssdf/publications).
- **Date/version/status:** Index updated 2026-04-13; lists final 1.1 (2022-02-03), draft 1.2 (2025-12-17), final 800-218A (2024-07-26).
- **Locators:** publications table.
- **Use/limits:** Rechecked A-S01–03 status. Detailed source practice/scope interpretation is explicitly reused from Wave 1 A's inspected PDFs, not a fresh full reread or new independent finding.

### RP-S28 — OWASP agentic threat guide

- **Author/publisher/type:** OWASP GenAI Security Project; primary community threat guide landing page.
- **Title/URL:** [OWASP Top 10 for Agentic Applications for 2026](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/).
- **Date/version/status:** 2025-12-09; 2026 edition.
- **Locators:** About; download metadata.
- **Use/limits:** Rechecked A-S11 bibliographic status; detailed PDF guidance remains reused A-S11. Community threat guidance is not a conformance test, measured frequency ranking or adopted SASDLC taxonomy.

### RP-S29 — SLSA build specification

- **Author/publisher/type:** SLSA community/OpenSSF ecosystem; normative community specification.
- **Title/URL:** [Build: Requirements for producing artifacts](https://slsa.dev/spec/v1.2/build-requirements).
- **Date/version/status:** Approved v1.2; 2025-11-24 release date reused from A-S14/E-S14.
- **Locators:** “Isolation strength” → “Isolated”; provenance requirements.
- **Use/limits:** Rechecked A-S15/E-S03/F-S06 foundation; no independent testing. This level concerns build supply-chain properties, not semantic code safety or SASDLC level equivalence.

### RP-S30 — CISA and partners Secure by Design

- **Author/publisher/type:** CISA and international joint authors; official ASD/ACSC co-author mirror of government guidance.
- **Title/URL:** [Shifting the balance of cybersecurity risk](https://www.cyber.gov.au/business-government/secure-design/secure-by-design/shifting-the-balance-of-cybersecurity-risk).
- **Date/version/status:** First published 2023-04-13, updated 2023-10-17, as recorded in A-S07; body rechecked.
- **Locators:** three principles; Principle 1 → demonstrating → secure defaults/field tests.
- **Use/limits:** Organizational responsibility guidance, not agent-product certification or a deterministic enforcement protocol. Same joint source as Wave 1, not extra independent support by counting every coauthor.

### RP-S31 — NCCoE identity project status

- **Author/publisher/type:** NIST NCCoE; official project page.
- **Title/URL:** [Software and AI Agent Identity and Authorization](https://www.nccoe.nist.gov/projects/software-and-ai-agent-identity-and-authorization).
- **Date/version/status:** Rolling project status; access 2026-09-26; “Reviewing Comments.”
- **Locators:** status; concept-paper explanation; subsequent planning paragraph.
- **Use/limits:** Rechecked A-S26. Concept paper concerns potential project scope; no finalized agent-identity standard inferred. Full concept paper not re-reviewed.


## Wave 2 targeted primary-source verification addendum — 2026-09-27 UTC

This additive note records targeted direct retrievals used to assess Wave 2 control claims. It does not revise the earlier Wave 1 records or change their stated retrieval dates. Retrieval on 2026-09-27 is not a publication or update date. The primary facts below support conventional practices and bounded observations; extensions to agent workflows are framework inferences identified in the Wave 2 evidence register.

### D-S01 — NIST SP 800-218, SSDF v1.1: focused Wave 2 locators

- **Primary URL:** [NIST SSDF v1.1 PDF](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-218.pdf).
- **Edition/date:** Version 1.1, final, 2022-02-03 as shown by the publication record and document. Directly opened 2026-09-27.
- **Verified locators:** Table 1 PO.1.1/PO.1.2 for security requirements; PS.1 for code protection; PS.2.1 for release-integrity information and signing-process management; PW.7/PW.8 for risk-based analysis/testing and results triage. For vulnerability response, RV.1.1 gathers and investigates potential reports; RV.1.2 reviews/analyzes/tests code to identify or confirm previously undetected vulnerabilities; RV.1.3 establishes a vulnerability disclosure/remediation policy and roles/processes; RV.2.1 assesses vulnerability risk to plan a response; RV.2.2 plans and implements the selected response; RV.3.1 addresses root-cause analysis.
- **Limits:** These are risk-based recommendations and examples, not a universal procedure or proof that a particular test set is sufficient. RV.1.2 is identification/confirmation, not remediation; risk assessment and response planning/implementation are RV.2.1/RV.2.2. SSDF does not prescribe agent authority, independent acceptance, or aggregate budget semantics.

### D-S09 — OWASP Secrets Management Cheat Sheet: focused Wave 2 locators

- **Primary URL:** [Secrets Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html).
- **Edition/date:** Rolling project guidance; no fixed edition or reliable publication/update date was displayed in the inspected page. Retrieved 2026-09-27.
- **Verified locators:** §§2.3, 2.6 and 2.7 discuss access control, audit events, and secret lifecycle; §3.1 discusses CI/CD hardening and limiting/protecting access.
- **Limits:** Informative guidance, not a formal standard or efficacy guarantee. The page is mutable and lacks a reliable date/snapshot. Applying these practices to agent delegation and every downstream consumer is a framework inference.

### D-S12 — NIST SP 800-53 Rev. 5: focused Wave 2 locators

- **Primary URL:** [NIST SP 800-53 Rev. 5 PDF](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf).
- **Edition/date:** September 2020; the cover says updates through 2020-12-10. This verification opened that PDF on 2026-09-27; it is not a new parse of the later 5.2.0 machine-readable catalog.
- **Verified locators:** CM-2 baseline configuration maintenance/review; CM-3 configuration change control and approvals; CM-5 access restrictions for changes; IA-4 identifier management; IA-5 authenticator management; AU-3 event-record content; AU-5 audit-process failure response; AU-9 audit-information protection; AU-12 audit generation; SI-12 information management and retention plus its PII-minimization enhancements; MP-6 sanitization for designated media before disposal/release/reuse. The existing source-record page references remain as recorded in D-S12; control identifiers are the stable locators used here.
- **Limits:** The controls are organization-tailored and do not establish complete agent workflow routes or runtime truth of an audit witness. SI-12 supports information lifecycle/privacy requirements; MP-6 is media sanitization, not proof of logical provider deletion, active-context erasure, or removal of irreversible external copies.

### D-S13 — NIST IR 8397: focused Wave 2 locators

- **Primary URL:** [NIST IR 8397 PDF](https://nvlpubs.nist.gov/nistpubs/ir/2021/NIST.IR.8397.pdf).
- **Edition/date:** Final, October 2021. Directly opened 2026-09-27.
- **Verified locators:** §1.3 scopes the guidance to executable computer programs and excludes ancillary material such as configuration, permissions, procedures, and hardware. §2 presents recommended verification techniques, including threat modeling and static/dynamic/code-based tests.
- **Limits:** The program-verification scope does not establish coverage of configuration or agent workflow predicates; recommended coverage measures are not universal security-sufficiency thresholds.

### E-S01 — NIST SP 800-160 Volume 1 Revision 1: focused Wave 2 locators

- **Primary URL:** [NIST SP 800-160 Volume 1 Revision 1 PDF](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-160v1r1.pdf).
- **Edition/date:** November 2022, Revision 1. Directly opened 2026-09-27. This identifies Volume 1 and does not refer to Volume 2.
- **Verified locators:** §3.3.3 discusses assurance-case reasoning and evidence methods (analysis, demonstration, inspection, testing/evaluation) related to stakeholder requirements; Appendix D §D.4.2; Appendix E.7 addresses compositional trustworthiness.
- **Limits:** Systems-security-engineering guidance supports assurance practice but does not establish the truth of a specific claim, mandate this catalog’s per-predicate record structure, or prescribe an agent-specific assurance level.

### D-S03 and D-S04 — SLSA Build v1.2 and artifact verification: focused Wave 2 locators

- **Primary URLs:** [Build requirements](https://slsa.dev/spec/v1.2/build-requirements); [artifact verification](https://slsa.dev/spec/v1.2/verifying-artifacts); [v1.2 release announcement](https://slsa.dev/blog/2025/11/announce-slsa-v1.2).
- **Edition/status:** The specification pages identify v1.2 as approved; the existing release record dates its announcement 2025-11-24. Pages directly reopened 2026-09-27.
- **Verified locators:** Build Platform Provenance generation and isolation-strength requirements; artifact-verification “How to verify” and Steps 1–2 check trusted builder identity, subject identity and expected source/build parameters.
- **Limits:** SLSA supports build provenance and artifact identity relative to configured trust roots and its stated threat model. It does not establish source intent, semantic safety, arbitrary runtime loading identity, or behavior outside the build/verifier boundary. Applying artifact identity to an agent’s requested-to-loaded-to-used chain is framework synthesis.
