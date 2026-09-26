# Wave 1 F source register

**Workstream:** F — Framework Red Team / Taxonomy Critic. **Evidence cutoff:** 2026-09-26 UTC. **Retrieved and checked:** 2026-09-26 UTC (local date 2026-09-27; clock checked at 21:04:56 UTC). These are primary sources, with the limitations below. No other Wave 1 reports or source fragments were read. Versioned documents are used for their stated claims, not asserted to be the newest available publication unless explicitly verified.

## F-S01 — Protection design principles

- **Organization / authors:** MIT-hosted author publication; Jerome H. Saltzer and Michael D. Schroeder.
- **Title:** *The Protection of Information in Computer Systems*, especially “I. Basic Principles of Information Protection.”
- **URL:** [Original paper — protection principles](https://www.mit.edu/~Saltzer/publications/protection/Basic.html)
- **Bibliographic landing page:** [Author-hosted paper landing page](https://www.mit.edu/~Saltzer/publications/protection/index.html)
- **Publication / version:** 1975 paper; author-hosted HTML transcription. HTML update date not stated. The body explicitly discusses systems “as of 1975”; exact journal issue metadata was not independently reverified in this pass.
- **Source type / primary-secondary:** Original technical paper; primary.
- **Workstream / relevance:** F; complete mediation, dynamic authority, common mechanisms, fail-safe defaults, separation of privilege, human interface design.
- **Claim locators:** I.A.2 paragraphs beginning “There is a consideration that cuts across all levels…” through dynamic revocation; I.A.3 items (a), (b), (c), (e), (f), (g), (h); concluding qualification that these are design warnings, not absolute rules.
- **Verification notes:** Opened full HTML text and landing page. Used for established design principles, not empirical claims about modern agents. No claim that a framework following the principles is automatically secure.

## F-S02 — Governance and continuous functions

- **Organization / author:** NIST.
- **Title:** *The NIST Cybersecurity Framework (CSF) 2.0*, NIST CSWP 29.
- **URL:** [NIST CSF 2.0 PDF](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.29.pdf)
- **Publication / version:** 2024-02-26; CSF 2.0.
- **Source type / primary-secondary:** Government cybersecurity framework; primary.
- **Workstream / relevance:** F; explicit governance ownership, concurrent functions, detection versus response and recovery.
- **Claim locators:** Section 2, printed pp. 3–5 (PDF pp. 8–10): GOVERN, relationships among functions, concurrent and continuous operation. Appendix A GOVERN categories are useful follow-up mapping targets.
- **Verification notes:** Opened PDF and inspected relevant text. CSF functions are outcome categories, not evidence that a particular number of SASDLC domains is optimal. Publication date taken from document, not search crawl metadata.

## F-S03 — Composition and assurance arguments

- **Organization / authors:** NIST; Ron Ross, Mark Winstead, Michael McEvilley.
- **Title:** *Engineering Trustworthy Secure Systems*, SP 800-160 Volume 1 Revision 1.
- **URL:** [NIST SP 800-160v1r1 PDF](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-160v1r1.pdf)
- **Metadata:** [NIST SP 800-160v1r1 metadata](https://csrc.nist.gov/pubs/sp/800/160/v1/r1/final)
- **Publication / version:** November 2022; Volume 1 Revision 1 final.
- **Source type / primary-secondary:** Government systems security engineering guidance; primary.
- **Workstream / relevance:** F; aggregate trustworthiness, explicit loss objectives, protective transitions, evidence and assumptions.
- **Claim locators:** Section 3 asset-loss discussion and Table 2, printed pp. 19–23; Section 4.3, printed pp. 35–36; Appendix E.5–E.8, printed pp. 86–88; Appendix F.2 assurance-case discussion, printed pp. 106–108. E.7 explicitly rejects assuming aggregate trustworthiness from component assertions, including the simple weakest-component intuition.
- **Verification notes:** Opened final PDF and metadata; inspected the cited sections. Security properties proposed in the F report are applications of these concepts, not NIST requirements for agents. No formal assurance proof was performed.

## F-S04 — Conventional separation, configuration, audit, response

- **Organization / author:** NIST / Joint Task Force.
- **Title:** *Security and Privacy Controls for Information Systems and Organizations*, SP 800-53 Revision 5.
- **URL:** [NIST SP 800-53r5 PDF](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf)
- **Metadata and update notice:** [NIST SP 800-53r5 metadata and update notice](https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final)
- **Publication / version:** September 2020, incorporating updates through 2020-12-10. Metadata page also announces Release 5.2.0 on 2025-08-27. The PDF text cited here is the December 2020 update, not an assertion that the PDF contains the complete 5.2.0 catalog.
- **Source type / primary-secondary:** Government security-control catalog; primary.
- **Workstream / relevance:** F; governance is not new; duties span systems; log protection and response have different functions.
- **Claim locators:** AC-5 and AC-6, printed p. 36 (PDF p. 63); CM-3, printed pp. 98–99; CM-5(4), printed p. 102; AU-9, printed pp. 74–75; IR-4, printed pp. 152–153.
- **Verification notes:** Opened PDF and metadata, inspected control text. A full 5.2.0 delta review was not performed; final normative mappings should use a chosen catalog release. Control references establish conventional precedents, not automatic applicability of all enhancements to L1.

## F-S05 — Secure SDLC integration

- **Organization / authors:** NIST; Murugiah Souppaya, Karen Scarfone, Donna Dodson.
- **Title:** *Secure Software Development Framework (SSDF) Version 1.1: Recommendations for Mitigating the Risk of Software Vulnerabilities*, SP 800-218.
- **URL:** [NIST SSDF 1.1 PDF](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-218.pdf)
- **Publication / version:** February 2022; SSDF 1.1 final.
- **Source type / primary-secondary:** Government secure-development guidance; primary.
- **Workstream / relevance:** F; inherited organizational foundation, integration into varied lifecycles, toolchains, evidence, end of support.
- **Claim locators:** Section 1, printed pp. 1–2; PO.1.2 examples concerning lifecycle/end of support, printed p. 5; PO.2.3 and PO.3.1–PO.3.3, printed p. 7; PW.1.2 exception records, printed p. 11.
- **Verification notes:** Opened PDF and inspected relevant practices. Uses this fixed final version as a conventional reference; no claim that it is the latest SSDF publication or that it specifically covers all agentic threat paths.

## F-S06 — SLSA threats and explicit limits

- **Organization / author:** SLSA community / OpenSSF.
- **Title:** *SLSA v1.2 — Threats & mitigations*.
- **URL:** [SLSA v1.2 threats and mitigations](https://slsa.dev/spec/v1.2/threats)
- **Publication / version:** v1.2, approved; release dated 2025-11-24 (F-S08). Individual page update date not shown.
- **Source type / primary-secondary:** Industry specification and threat model; primary.
- **Workstream / relevance:** F; common control of accounts, review binding, build cache, malicious producers, availability gaps, verifier-policy attacks.
- **Claim locators:** Source threats (A); (B1) “Single actor controls multiple accounts”; (B2) review/context cases; (B3) rubber stamping; (E) “Poison the build cache”; “Availability threats”; “Verification threats / Tamper with recorded expectations.”
- **Verification notes:** Read v1.1 first, noticed retired status, then opened and checked v1.2. Final conclusions use v1.2. SLSA's examples are threat-model examples, not verified incident reports. Do not repeat v1.1's outdated statement that SLSA does not address source threats.

## F-S07 — SLSA artifact verification

- **Organization / author:** SLSA community / OpenSSF.
- **Title:** *SLSA v1.2 — Build: Verifying artifacts*.
- **URL:** [SLSA v1.2 artifact verification](https://slsa.dev/spec/v1.2/verifying-artifacts)
- **Publication / version:** v1.2, approved; release 2025-11-24. Individual page update date not shown.
- **Source type / primary-secondary:** Industry specification guidance; primary.
- **Workstream / relevance:** F; provenance has value only when checked against authorized expectations and applicable roots of trust.
- **Claim locators:** “How to verify”; “Step 1: Check SLSA Build level”; “Step 2: Check expectations”; “Forming Expectations.”
- **Verification notes:** Opened page and inspected text. Distinguish artifact authenticity/build claims from semantic safety and the trustworthiness of the producer. Extension to non-build agent execution evidence is a recommendation, not an existing SLSA guarantee.

## F-S08 — SLSA version and separate tracks

- **Organization / author:** SLSA community / OpenSSF.
- **Title:** *Announcing SLSA v1.2*; *SLSA v1.2 — Tracks*.
- **URLs:** [SLSA v1.2 release announcement](https://slsa.dev/blog/2025/11/announce-slsa-v1.2) ; [SLSA v1.2 tracks](https://slsa.dev/spec/v1.2/tracks)
- **Publication / version:** 2025-11-24 release announcement; v1.2 approved specification.
- **Source type / primary-secondary:** Official release announcement and specification; primary.
- **Workstream / relevance:** F; source and build guarantees have distinct threat models and levels; avoid scalar level equivalence.
- **Claim locators:** Release announcement's Source Track introduction; Tracks introductory paragraph and Build/Source descriptions.
- **Verification notes:** Both pages opened. No equivalence asserted between SLSA levels and SASDLC L1–L3.

## F-S09 — Delegation semantics and revocation gaps

- **Organization / authors:** IETF; Michael B. Jones, Anthony Nadalin, Brian Campbell (editor), John Bradley, Chuck Mortimore.
- **Title:** *OAuth 2.0 Token Exchange*, RFC 8693.
- **URL:** [RFC 8693 — OAuth 2.0 Token Exchange](https://www.rfc-editor.org/rfc/rfc8693.html)
- **Publication / version:** January 2020; RFC 8693, Proposed Standard.
- **Source type / primary-secondary:** Protocol standard; primary.
- **Workstream / relevance:** F; principal versus actor, delegation versus impersonation, token exchange does not automatically propagate revocation.
- **Claim locators:** Section 1.1; Section 2.1 paragraph beginning “Furthermore, the exchange is a one-time event…”; Section 4.1 nested `act` claims and access-control interpretation; Section 5 security considerations.
- **Verification notes:** Opened full HTML and relevant clauses. Crucial limitation: nested prior actors are informational only under RFC 8693 and must not be treated as an authorization chain by the resource server. A framework needing transitive attenuation/revocation needs additional issuer/enforcement design; an `act` field is not sufficient.

## F-S10 — Protocol authorization is a separate boundary

- **Organization / author:** Model Context Protocol maintainers.
- **Title:** *MCP specification 2025-06-18 — Authorization*.
- **URL:** [Official MCP 2025-06-18 authorization text](https://raw.githubusercontent.com/modelcontextprotocol/modelcontextprotocol/main/docs/specification/2025-06-18/basic/authorization.mdx)
- **Readable repository URL:** [MCP authorization source in GitHub](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/docs/specification/2025-06-18/basic/authorization.mdx)
- **Publication / version:** Specification version 2025-06-18; retrieved from the version-named directory on the mutable `main` branch. File last-update date and immutable commit were not established.
- **Source type / primary-secondary:** Official protocol specification; primary, version-directory verified with snapshot limitation.
- **Workstream / relevance:** F; token audience, consent, separate upstream tokens, limits of tool registration as security.
- **Claim locators:** Security Considerations → Token Audience Binding and Validation; Confused Deputy Problem; Access Token Privilege Restriction.
- **Verification notes:** Opened raw official text. Requested versioned Security Best Practices page redirected to [Redirected MCP 2025-11-25 security guidance](https://modelcontextprotocol.io/docs/2025-11-25/tutorials/security/security_best_practices) ; it was not treated as a frozen 2025-06-18 document. Main report relies on the authorization text above. No claim of product conformance, current implementation behavior, or incident occurrence.

## F-S11 — Resource authorization and enforcement

- **Organization / authors:** NIST; Scott Rose, Oliver Borchert, Stu Mitchell, Sean Connelly.
- **Title:** *Zero Trust Architecture*, SP 800-207.
- **URL:** [NIST SP 800-207 PDF](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-207.pdf)
- **Metadata:** [NIST SP 800-207 metadata](https://csrc.nist.gov/pubs/sp/800/207/final)
- **Publication / version:** 2020-08-11; final.
- **Source type / primary-secondary:** Government architecture guidance; primary.
- **Workstream / relevance:** F; authenticated identity and approved network location do not establish action authority; policy decision/enforcement distinction.
- **Claim locators:** Section 2.1 tenets 2–5, printed pp. 6–7; Section 3 logical components, printed pp. 9–10.
- **Verification notes:** Opened metadata and PDF, inspected tenets and policy enforcement point. This is architecture guidance, not proof that any “zero trust” branded gateway provides complete mediation.

## F-S12 — Human oversight has empirical limitations

- **Organization / author:** NASA Ames-hosted contractor research; Linda J. Skitka, University of Illinois.
- **Title:** *Automation: Decision Aid or Decision Maker?*, NASA/CR-1998-207767.
- **URL:** [NASA decision-aid research metadata and abstract](https://ntrs.nasa.gov/citations/19980048379)
- **Report link:** [NASA full report — retrieval failed](https://ntrs.nasa.gov/api/citations/19980048379/downloads/19980048379.pdf)
- **Publication / version:** NTRS metadata publication date 1998-01-01; report number above. This may be year-level publication represented as January 1, rather than a verified day of release.
- **Source type / primary-secondary:** Original experimental research, official repository abstract; primary abstract verified, full report not fully retrieved.
- **Workstream / relevance:** F; human review cannot be equated with an infallible independent boundary.
- **Claim locators:** NTRS abstract, comparison of aided and unaided decision contexts; definitions of omission/commission in the indexed opening of the report.
- **Verification notes:** Opened official metadata and abstract. PDF open returned an internal error; full methods/results were not reviewed. Use only the narrow qualitative finding that decision aids can improve performance while introducing characteristic error modes. No numeric effect size, generalization to coding-agent approval, or recommended reviewer count is claimed.

## F-S13 — Secrets include more than identity credentials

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
