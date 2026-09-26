# D source register — Conventional secure SDLC baseline

**Workstream:** D for every entry. **Access date / cutoff:** 2026-09-26 UTC. Sources were opened through primary publisher pages; search snippets alone were not used for substantive requirements. Entries are primary sources for their own specifications, recommendations, or product semantics. “Primary” does not establish that a vendor statement is an independently measured security guarantee. The report's proposed L1 choices remain recommendations.

Rolling pages have no proven immutable historical snapshot unless stated. Dates shown by a search engine were not substituted for publication dates. Section/control identifiers are preferred over transient browser line numbers.

## D-S01 — NIST SSDF v1.1

- **Organization/authors:** NIST; Murugiah Souppaya, Karen Scarfone, Donna Dodson.
- **Title / URL:** [Secure Software Development Framework (SSDF) Version 1.1: Recommendations for Mitigating the Risk of Software Vulnerabilities, SP 800-218](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-218.pdf). [Publication record](https://csrc.nist.gov/pubs/sp/800/218/final).
- **Date/version/status:** February 2022; publication record February 3, 2022; version 1.1; final.
- **Type / primary-secondary:** Government secure-development guidance; primary.
- **Relevance:** Stable conventional development outcomes and distinction between practices and notional implementation examples.
- **Claim locators:** Executive summary p. vi and §1 pp. 1–3 for outcome-based, risk-based use; Table 1 PO.1–PO.4; PO.3.3; PO.4.1/.2; PO.5.1/.2; PS.1.1; PW.1; PW.4.4; PW.7/PW.8; RV.1–RV.3. Printed page numbers differ from PDF indices by eight pages in main text.
- **Verification notes:** Publication metadata and PDF opened; relevant tasks inspected. Not a claim that every implementation example is mandatory or that the framework mandates a particular branch product, token lifetime, or test tool. Stable final document, not draft v1.2.

## D-S02 — NIST SSDF publication status

- **Organization:** NIST CSRC.
- **Title / URL:** [Secure Software Development Framework — Publications](https://csrc.nist.gov/projects/ssdf/publications).
- **Date/version/status:** Page created February 25, 2021; updated April 13, 2026. Lists SP 800-218 Rev. 1 / SSDF v1.2 as draft, released December 17, 2025; v1.1 final February 3, 2022.
- **Type / primary-secondary:** Official publication-status index; primary.
- **Relevance:** Prevent treating a draft revision as a final baseline.
- **Claim locator:** Publications table, entries SP 800-218 Rev. 1 and SP 800-218.
- **Verification notes:** Index retrieved. Draft body was not analyzed by this workstream and supplies no candidate-control requirements. No claim about adoption obligations.

## D-S03 — SLSA v1.2 Build requirements

- **Organization:** SLSA community / OpenSSF, Linux Foundation.
- **Title / URL:** [Build: Requirements for producing artifacts](https://slsa.dev/spec/v1.2/build-requirements).
- **Date/version/status:** Version 1.2, Approved; release date November 24, 2025 from D-S15. Page-specific editorial date absent.
- **Type / primary-secondary:** Open consensus technical specification; primary.
- **Relevance:** Provenance assurance, signer isolation, build trust boundary, state/cache isolation, and clear limits of build claims.
- **Claim locators:** Overview → Build levels; Build Platform → Provenance generation (Exists/Authentic/Unforgeable); Isolation strength (Hosted/Isolated), including final paragraph distinguishing hermeticity.
- **Verification notes:** Versioned page opened and detailed requirements inspected. Conformance keywords apply to SLSA, not automatically to this framework. Build L3 does not prevent intentionally insecure producer builds; resolved dependency completeness remains best effort. No full SLSA conformance assessment performed.

## D-S04 — SLSA v1.2 verification

- **Organization:** SLSA community / OpenSSF, Linux Foundation.
- **Title / URL:** [Build: Verifying artifacts](https://slsa.dev/spec/v1.2/verifying-artifacts).
- **Date/version/status:** Version 1.2; Approved; release November 24, 2025. No page update date shown.
- **Type / primary-secondary:** Specification-associated technical guidance; primary.
- **Relevance:** Verification at consumption; distinction between signatures, expected build behavior, and security of the build platform itself.
- **Claim locators:** How to verify; Step 1: Check SLSA Build level (signature, subject/digest, trust roots); Step 2: Check expectations (builder, canonical repository, buildType, externalParameters); threat notes under Step 1.
- **Verification notes:** Full relevant verification steps opened. Recommendations use SHOULD/MAY; local fail-closed admission is a proposed framework decision. Build-platform compromise and unintended package selection are explicit limits; no assertion that signing proves safe code.

## D-S05 — SLSA v1.2 Source requirements

- **Organization:** SLSA community / OpenSSF, Linux Foundation.
- **Title / URL:** [Source: Requirements for producing source](https://slsa.dev/spec/v1.2/source-requirements).
- **Date/version/status:** Version 1.2; Approved; release November 24, 2025. No page-specific date shown.
- **Type / primary-secondary:** Open consensus technical specification; primary.
- **Relevance:** Source history, policy continuity, review authority, and revision/context binding.
- **Claim locators:** Definitions → Source Roles; Basics → Source L2/L3/L4; Requirements → Organization → Continuous technical controls; Source Control System → Two-party review (final revision approved, context-specific approvals); Onboarding.
- **Verification notes:** Source track is distinct from Build track. Two-party review permits specified combinations in the normative row; the report does not claim two additional reviewers beyond an author are universally required. Current SLSA conformance should be checked against the full row. Onboarding does not retroactively certify prior revisions.

## D-S06 — GitHub protected branches

- **Organization:** GitHub.
- **Title / URL:** [About protected branches](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches).
- **Date/version/status:** Rolling GitHub Docs; publication/update date absent; accessed cutoff date.
- **Type / primary-secondary:** Official product technical documentation; primary for documented semantics.
- **Relevance:** Administrator bypass defaults, stale review handling, check-status semantics, and policy enforcement caveats.
- **Claim locators:** About branch protection rules; Require pull request reviews before merging; Require status checks before merging; Do not allow bypassing the above settings.
- **Verification notes:** Page and relevant sections opened. Required check statuses include successful, skipped, and neutral; implementation must distinguish a required check genuinely running from a nominal status. Plan/product availability varies; no implementation was tested. No archived snapshot captured.

## D-S07 — GitHub Actions secure use

- **Organization:** GitHub.
- **Title / URL:** [Secure use reference](https://docs.github.com/en/actions/reference/security/secure-use). Older security-hardening URL redirects here.
- **Date/version/status:** Rolling GitHub Docs; no date/version shown.
- **Type / primary-secondary:** Official technical security guidance; primary.
- **Relevance:** Third-party action integrity, workflow privilege, self-hosted runner exposure, and limits of disposal without clean infrastructure.
- **Claim locators:** Using third-party actions → Pin actions to a full-length commit SHA; Self-hosted runners; Using just-in-time runners; runner environment/network warnings.
- **Verification notes:** Opened direct sections. These product warnings demonstrate why generic “runner isolation” needs testing; they do not prove every other platform has the same behavior. No repository or infrastructure was modified/tested.

## D-S08 — GitHub Actions OIDC

- **Organization:** GitHub.
- **Title / URL:** [OpenID Connect](https://docs.github.com/en/actions/concepts/security/openid-connect).
- **Date/version/status:** Rolling GitHub Docs; no overall publication/update date shown.
- **Type / primary-secondary:** Official architecture/product documentation; primary.
- **Relevance:** Workload federation, expiring cloud credentials, and claim-bound trust decisions.
- **Claim locators:** Benefits of using OIDC; How OIDC integrates with GitHub Actions; Understanding the OIDC token.
- **Verification notes:** Claims must match cloud role trust conditions; short-lived is not equivalent to minimal authority or immediate revocation. Report does not depend on newer optional custom-claim features or a particular repository-subject string. Real provider lifetime/revocation semantics need separate testing. Rolling source; no immutable historical revision recorded.

## D-S09 — OWASP secret management

- **Organization:** OWASP Cheat Sheet Series contributors.
- **Title / URL:** [Secrets Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html).
- **Date/version/status:** Living guidance; no publication/update date or release number exposed on the inspected page.
- **Type / primary-secondary:** Community technical guidance; primary for its recommendations, not a formal standard.
- **Relevance:** Secret distribution, access, auditing, lifecycle, and CI/CD administration.
- **Claim locators:** §§2.3 Access Control; 2.6 Auditing; 2.7 Secret Lifecycle; 2.9 Downtime/Break-glass/Backup and Restore; 3.1 Hardening your CI/CD pipeline; 3.2 Where should a secret be; 3.3–3.5.
- **Verification notes:** Relevant sections retrieved. Do not generalize incidental passwordless/OIDC marketing language into a guarantee against phishing or bearer-token theft. Framework uses narrowly supported secret-control patterns. No archived revision captured.

## D-S10 — PyPA secure installation

- **Organization:** Python Packaging Authority / pip maintainers.
- **Title / URL:** [Secure installs](https://pip.pypa.io/en/stable/topics/secure-installs/).
- **Date/version/status:** Page displayed pip documentation v26.2.1; exact publication/update date absent. Version label observed; release date not independently verified.
- **Type / primary-secondary:** Official package-manager technical documentation; primary.
- **Relevance:** Content pinning, complete dependency hashing, and expected-digest trust.
- **Claim locators:** Hash-checking Mode → Additional restrictions; Forcing Hash-checking mode; Using hashes from PyPI (or other index servers); Do not use setuptools directly.
- **Verification notes:** Current page opened. Attempts to retrieve `/en/25.2/` failed, so do not imply a frozen historic snapshot. Report relies on documented hash/origin principles, not the newly mentioned optional bypass flag. Installing a vetted hash still does not prove package behavior is safe.

## D-S11 — PyPA index selection

- **Organization:** Python Packaging Authority / pip maintainers.
- **Title / URL:** [pip install](https://pip.pypa.io/en/stable/cli/pip_install/).
- **Date/version/status:** Documentation displayed v26.2.1; exact page publication/update date absent.
- **Type / primary-secondary:** Official package-manager reference; primary.
- **Relevance:** Dependency confusion and private/public registry resolution.
- **Claim locator:** Examples → “Search an additional index during install” → warning for `--extra-index-url`.
- **Verification notes:** Warning explicitly describes selection of an attacker-published same-name public package. Evidence is for pip's documented resolution hazard, not a claim that all ecosystems resolve names identically. No exploit or package installation performed.

## D-S12 — NIST SP 800-53 Rev. 5

- **Organization:** NIST, Joint Task Force.
- **Title / URL:** [Security and Privacy Controls for Information Systems and Organizations](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf).
- **Date/version/status:** Revision 5, September 2020; cited PDF incorporates December 10, 2020 updates; final. This entry identifies that static edition, not the latest machine-readable catalog release.
- **Type / primary-secondary:** Government control catalog; primary.
- **Relevance:** Separation of duties, least privilege, identity, logging, and evidence integrity.
- **Claim locators:** AC-2; AC-5 (printed p. 36); AC-6; IA-2(1)/(2); AU-9 (printed p. 74) and AU-9(4)/(5); AU-12 and AU-12(1) (printed p. 78).
- **Verification notes:** PDF opened and cited controls inspected. Organization-defined parameters and selection of enhancements require explicit local decisions. Citing the catalog does not claim that every control is required for every system or that this proposed baseline has a NIST authorization.

## D-S13 — NIST developer verification

- **Organization/authors:** NIST; Paul E. Black, Vadim Okun, Barbara Guttman.
- **Title / URL:** [Guidelines on Minimum Standards for Developer Verification of Software, NIST IR 8397](https://nvlpubs.nist.gov/nistpubs/ir/2021/NIST.IR.8397.pdf). [Publication record](https://csrc.nist.gov/pubs/ir/8397/final).
- **Date/version/status:** October 2021; final.
- **Type / primary-secondary:** Government technical guidance; primary.
- **Relevance:** Security-testing portfolio, negative cases, coverage, and testing scope limitations.
- **Claim locators:** §1.3 Scope; §2 Recommended Minimum Standard for Developer Testing; §§2.1–2.11; §2.6 Black Box Test Cases; §2.7 Code-Based Test Cases.
- **Verification notes:** PDF and publication record opened. The document recommends 80% code coverage; this workstream explicitly declines to equate that metric with universal security assurance. Configuration/policy verification extends the document's narrow executable-software scope.

## D-S14 — NIST incident response

- **Organization/authors:** NIST; Alexander Nelson, Sanjay Rekhi, Murugiah Souppaya, Karen Scarfone.
- **Title / URL:** [Incident Response Recommendations and Considerations for Cybersecurity Risk Management: A CSF 2.0 Community Profile, SP 800-61 Rev. 3](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-61r3.pdf). [Publication record](https://csrc.nist.gov/pubs/sp/800/61/r3/final).
- **Date/version/status:** April 2025; record April 3, 2025; final, not withdrawn initial public draft.
- **Type / primary-secondary:** Government technical guidance / CSF community profile; primary.
- **Relevance:** Response exercises, evidence integrity, containment, persistence removal, and recovery verification.
- **Claim locators:** ID.IM-02 (printed p. 19); RS.AN-06/07 (p. 29); RS.MI-01/02 (pp. 32–33); RC.RP-03/05 (p. 34).
- **Verification notes:** Publication record, PDF, and relevant profile rows opened. Specific token revocation and artifact quarantine procedures in the candidate are proposed SDLC applications, not quoted NIST protocols. No universal response deadline inferred.

## D-S15 — SLSA v1.2 release date

- **Organization:** SLSA community.
- **Title / URL:** [Announcing SLSA v1.2](https://slsa.dev/blog/2025/11/announce-slsa-v1.2).
- **Date/version/status:** November 24, 2025; release announcement.
- **Type / primary-secondary:** Original project announcement; primary.
- **Relevance:** Establishes pre-cutoff release of the version used for D-S03–05.
- **Claim locator:** Article heading/date and announcement body.
- **Verification notes:** Official article opened. Normative requirements come from versioned specification pages, not the announcement. Does not establish the date of every later editorial revision.

## D-S16 — NSA/CISA CI/CD guidance, body not verified

- **Organizations:** US National Security Agency and Cybersecurity and Infrastructure Security Agency.
- **Title / URL:** [NSA and CISA Best Practices to Secure Cloud Continuous Integration/Continuous Delivery Environments](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/3441780/nsa-and-cisa-best-practices-to-secure-cloud-continuous-integrationcontinuous-de/).
- **Date/version/status:** June 28, 2023 press release; linked Cybersecurity Information Sheet titled “Defending Continuous Integration/Continuous Delivery (CI/CD) Environments.” PDF version not verified.
- **Type / primary-secondary:** Official publication announcement; primary for existence, date, and stated scope only.
- **Relevance:** Conventional CI/CD guidance research lead and explicit coverage limitation.
- **Claim locator:** Press-release date; paragraphs announcing guidance and summarizing authentication/access, development environments/tools, and development-process scope.
- **Verification notes:** Announcement opened successfully. Linked defense.gov PDF and alternative spelling returned retrieval error/403. **UNVERIFIED BODY: do not cite its detailed controls as primary evidence from this workstream.** No third-party summary substituted.
