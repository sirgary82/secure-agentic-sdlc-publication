# Wave 1 E — Source register

Workstream: **E — High-Assurance Architecture**. Access date and research cutoff: **2026-09-26 UTC**. The local date became September 27; dates here use UTC consistently. Source IDs are stable within this workstream. Main report: [E-high-assurance.md](../E-high-assurance.md).

Verification means the primary page/PDF and the cited passages were retrieved and inspected. It does not mean the source's implementation claims were independently tested. Rolling pages were not archived or content-hashed; no historic exact text is asserted beyond the observed access date. Publication dates are taken from the document or publisher, never inferred from search-engine crawl estimates. All entries are primary unless explicitly described otherwise.

## E-S01 — Engineering Trustworthy Secure Systems

- **Organization/authors:** NIST; Ron Ross, Mark Winstead, Michael McEvilley.
- **URL:** [SP 800-160 Vol. 1 Rev. 1 PDF](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-160v1r1.pdf); [publisher record](https://csrc.nist.gov/pubs/sp/800/160/v1/r1/final).
- **Date/version/status:** November 2022; final publication history dated 2022-11-16; Vol. 1 Rev. 1. Not a draft.
- **Source type / primary-secondary:** government systems-security engineering guidance / primary.
- **Workstream/relevance:** E; assurance cases, trust boundaries, protection mechanisms, scope and evidence.
- **Locators:** Appendix D §D.4.2, Table 3, printed pp. 77–79 (PDF pages 93–95); Appendix E “Trustworthy System Control”; Appendix F §F.2.2, printed p. 107 (PDF page 123); assurance-case discussion printed pp. 35–36.
- **Verification notes:** publisher record and 195-page PDF retrieved; relevant passages inspected. Not a claim that all 195 pages were audited or that following guidance certifies a system. No later-version comparison performed.

## E-S02 — Developing Cyber-Resilient Systems: A Systems Security Engineering Approach

- **Organization/authors:** NIST; Ron Ross, Victoria Pillitteri, Richard Graubart, Deborah Bodeau, Rosalie McQuaid.
- **URL:** [SP 800-160 Vol. 2 Rev. 1 PDF](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-160v2r1.pdf); [publisher record](https://csrc.nist.gov/pubs/sp/800/160/v2/r1/final).
- **Date/version/status:** December 2021; Vol. 2 Rev. 1; final. Exact day not used in this report.
- **Source type / primary-secondary:** government resilience engineering guidance / primary.
- **Workstream/relevance:** E; compromised-system operation, recovery, non-persistence, dependencies, and control tradeoffs.
- **Locators:** §§2.1, 3.1.4 “Cyber Resiliency Conflicts and Synergies,” printed pp. 26–27; Appendix D §D.5.2.11 “Maximize Transience,” printed pp. 129–130.
- **Verification notes:** publisher record and 310-page PDF retrieved; relevant sections inspected. The non-persistence/monitoring conflict is explicit, not inferred from terminology alone. Detailed ATT&CK tables are not relied upon for individual threat claims.

## E-S03 — SLSA v1.2: Build — Requirements for producing artifacts

- **Organization:** SLSA Community / OpenSSF / Linux Foundation.
- **URL:** [versioned specification](https://slsa.dev/spec/v1.2/build-requirements).
- **Date/version/status:** v1.2, Approved; release date 2025-11-24 verified by E-S14. Page has no independently established update timestamp.
- **Source type / primary-secondary:** community technical specification / primary.
- **Workstream/relevance:** E; protected provenance generation, build isolation, cache contamination, limitations of Build L3.
- **Locators:** “Provenance generation,” especially “Provenance is Unforgeable”; “Isolation strength,” “Isolated”; final note distinguishing isolation from hermeticity; producer note concerning removed v0.1 requirements.
- **Verification notes:** full relevant requirement tables retrieved. Used stable v1.2, not the search-returned v1.2-rc1 or v0.1 pages. External parameters must be enumerated at Build L3; dependency completeness remains best effort. Build L3 expressly permits intentionally requested risky behavior. No implementation or conformance assessment performed.

## E-S04 — SLSA v1.2: Build — Verifying artifacts

- **Organization:** SLSA Community / OpenSSF / Linux Foundation.
- **URL:** [versioned specification](https://slsa.dev/spec/v1.2/verifying-artifacts).
- **Date/version/status:** v1.2, Approved; released 2025-11-24 per E-S14; exact page update date unavailable.
- **Source type / primary-secondary:** verification guidance within specification / primary.
- **Workstream/relevance:** E; consumer expectations, builder roots of trust, digest binding, process checks.
- **Locators:** “How to verify”; “Step 1: Check SLSA Build level”; “Step 2: Check expectations”; “Forming Expectations.”
- **Verification notes:** page and verification procedure retrieved. Distinguishes producer claim from verifier trust in a builder. Report's transaction-bound authorization, safety checks, and emergency behavior are recommendations beyond the source's procedure.

## E-S05 — Definitions

- **Organization:** Reproducible Builds project.
- **URL:** [Definitions](https://reproducible-builds.org/docs/definition/).
- **Date/version/status:** rolling documentation; no publication/update date or release version established; observed 2026-09-26 UTC.
- **Source type / primary-secondary:** project's normative terminology / primary.
- **Workstream/relevance:** E; exact scope of reproducibility and specified artifacts/environment.
- **Locators:** “When is a build reproducible?”, opening definition and following paragraph identifying who specifies environment, instructions, source, and artifact scope.
- **Verification notes:** definition body retrieved. Not an independent empirical study of reproducibility success, origin, or malware detection. No immutable revision pinned.

## E-S06 — Hermeticity

- **Organization:** Bazel project / Google-hosted source repository.
- **URL:** [pinned documentation source](https://bazel.googlesource.com/bazel/%2B/e93ea272d303248862ce5682863df05d9ee4ae36/docs/versions/7.2.0/basics/hermeticity.mdx).
- **Date/version/status:** documentation for Bazel 7.2.0 at commit `e93ea272d303248862ce5682863df05d9ee4ae36`; blob `e3617af4c2643ed6d970b9a2d4aee0dc4a89dba7`. Commit/publication date was not retrieved. This is a pinned documentation snapshot, not a draft standard.
- **Source type / primary-secondary:** engineering/product documentation / primary.
- **Workstream/relevance:** E; explicit inputs, host independence, non-hermetic actions, deterministic behavior.
- **Locators:** “Overview,” “Identifying non-hermeticity,” “Troubleshooting non-hermetic builds.”
- **Verification notes:** Google-hosted source file retrieved after the rendered versioned documentation URL failed. Mechanism/terminology evidence only; does not establish that selecting Bazel makes a particular build secure or hermetic. No claim about the newest Bazel version.

## E-S07 — A Zero Trust Architecture Model for Access Control in Cloud-Native Applications

- **Organization/authors:** NIST; Ramaswamy Chandramouli and Zack Butcher.
- **URL:** [SP 800-207A PDF](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-207A.pdf); [publisher record](https://csrc.nist.gov/pubs/sp/800/207/a/final).
- **Date/version/status:** September 2023; final publication dated 2023-09-13 in publisher materials. PDF title ends “in Multi-Location Environments”; CSRC record uses “in Multi-Cloud Environments.” Both refer to SP 800-207A; do not silently present them as different publications.
- **Source type / primary-secondary:** government architecture guidance / primary.
- **Workstream/relevance:** E; workload/service identity, external enforcement, identity and network policies, reauthentication tradeoff.
- **Locators:** printed pp. 7–11 (PDF pages 15–19), “Designing a Policy Framework”; ID-SEG-REC-1 through ID-SEG-REC-5; “Limitations of Identity-Based Segmentation Policies”; “Multi-Tier Policies.”
- **Verification notes:** relevant PDF passages retrieved in detail. Distinguishes per-connection authentication from request/resource authorization. User-origin assumption is identified as an applicability gap for unattended agents. Legal/compliance examples in the source are not used as independent current legal claims.

## E-S08 — SPIRE Concepts

- **Organization:** SPIFFE/SPIRE project.
- **URL:** [SPIRE Concepts](https://spiffe.io/docs/latest/spire-about/spire-concepts/).
- **Date/version/status:** rolling `latest` documentation, observed 2026-09-26 UTC; no page publication date or release version established.
- **Source type / primary-secondary:** official implementation documentation / primary.
- **Workstream/relevance:** E; workload identity issuance, attestation selectors, node and workload trust dependencies.
- **Locators:** “Registration Entries,” “Attestation,” node/workload attestation sequences, especially selector matching and platform-specific trusted parties.
- **Verification notes:** relevant body retrieved. Here “agent” means the SPIRE node component, not an AI agent. Documentation explains identity assertion; it does not prove workload intent, code correctness, or uncompromised hosts. No immutable snapshot.

## E-S09 — SPIFFE Workload Endpoint

- **Organization:** SPIFFE project.
- **URL:** [specification](https://spiffe.io/docs/latest/spiffe-specs/spiffe_workload_endpoint/).
- **Date/version/status:** page identifies specification stability as **Stable**; rolling `latest` publication with no numeric version/update date established; observed 2026-09-26 UTC.
- **Source type / primary-secondary:** project protocol specification / primary.
- **Workstream/relevance:** E; bootstrap trust, identity socket access, local/out-of-band authentication.
- **Locators:** §§2 “Accessibility,” 3 “Transport,” 3.1 “Transport Security,” 5 “Authentication.”
- **Verification notes:** relevant sections retrieved. Endpoint must not require direct client authentication and should instead use out-of-band authenticity checks. This is not a recommendation to expose an unauthenticated identity endpoint to an arbitrary network. Host-local access and implementation assumptions matter. Canonical GitHub source linked by the page was not pinned.

## E-S10 — OAuth 2.0 Token Exchange

- **Organization/authors:** IETF; Michael Jones, Anthony Nadalin, Brian Campbell (editor), John Bradley, Chuck Mortimore.
- **URL:** [RFC 8693](https://www.rfc-editor.org/rfc/rfc8693.html); [RFC Editor information page](https://www.rfc-editor.org/info/rfc8693/).
- **Date/version/status:** January 2020; RFC 8693; published Standards Track / Proposed Standard, not an Internet-Draft.
- **Source type / primary-secondary:** protocol standard / primary.
- **Workstream/relevance:** E; delegation versus impersonation, brokered tokens, audience/resource/scope, revocation limits.
- **Locators:** §§1, 1.1, 2.1, 2.1.1, 4.1; especially §2.1 paragraph on lack of tight linkage between input/output tokens.
- **Verification notes:** RFC body and status retrieved. Trust model and token security details are not fully specified by this RFC. No automatic revocation-chain guarantee; report's stronger broker policy is explicitly a recommendation. Errata were not exhaustively audited.

## E-S11 — Security Model

- **Organization:** Sigstore project.
- **URL:** [Security Model](https://docs.sigstore.dev/about/security/).
- **Date/version/status:** rolling documentation; no publication/update date or product version established; observed 2026-09-26 UTC.
- **Source type / primary-secondary:** official security architecture documentation / primary.
- **Workstream/relevance:** E; identity-bound signing, short-lived certificates, historical signature validity, transparency monitoring limits.
- **Locators:** “Proving Identity in Sigstore,” “Short Lived Certificates,” “Putting it All Together,” “What Sigstore Doesn't Guarantee.”
- **Verification notes:** page body inspected. Does not independently verify the public service's operational security. Use qualified claims about the described design. No immutable snapshot.

## E-S12 — Threat Model

- **Organization:** Sigstore project.
- **URL:** [Threat Model](https://docs.sigstore.dev/about/threat-model/).
- **Date/version/status:** rolling documentation; no numeric version or publication/update date established; observed 2026-09-26 UTC.
- **Source type / primary-secondary:** official threat model / primary.
- **Workstream/relevance:** E; limits of signatures, trusted identities/issuers, trust-root compromise, freshness, revocation, monitoring.
- **Locators:** “Secure distribution (and revocation) of Sigstore key material”; “Policy considerations”; “Identity monitors.”
- **Verification notes:** relevant sections retrieved. The report relies on the explicit limitation that signature identity does not settle trust/security, not on every service-specific detail. Offline/threshold-root mechanisms are examples rather than a universal L3 mandate. No immutable snapshot.

## E-S13 — Software Assurance and Software Safety Standard

- **Organization:** National Aeronautics and Space Administration (NASA).
- **URL:** [NASA-STD-8739.8B PDF](https://standards.nasa.gov/sites/default/files/standards/NASA/B/0/NASA-STD-87398RevB.pdf).
- **Date/version/status:** approved 2022-09-08; NASA-STD-8739.8B; approved technical standard, superseding Rev. A. Date verified from title page, not the inconsistent search-engine age estimate.
- **Source type / primary-secondary:** government software assurance/safety standard / primary.
- **Workstream/relevance:** E; independence, objective evidence, lifecycle and off-nominal behavior, risk-tailored IV&V.
- **Locators:** §4.4.1.1–4.4.1.7, document pp. 48–49 of 65; §4.4.2.42, objective acceptance criteria for nominal/off-nominal tests.
- **Verification notes:** title/history pages and IV&V passages retrieved. NASA-specific applicability is not generalized into a claim of mandatory commercial practice or automatic NASA compliance. Broader certification regimes were outside this workstream's verified coverage.

## E-S14 — Announcing SLSA v1.2

- **Organization/author:** SLSA Community.
- **URL:** [release announcement](https://slsa.dev/blog/2025/11/announce-slsa-v1.2).
- **Date/version/status:** 2025-11-24; announcement of released v1.2, not an RC announcement.
- **Source type / primary-secondary:** official release announcement / primary.
- **Workstream/relevance:** E; establishes date/version/status for E-S03/E-S04 and avoids applying old alpha requirements as current.
- **Locators:** title/date; opening release paragraph; paragraph announcing Source Track; final paragraph distinguishing continuing Build Environment/Dependency Track development.
- **Verification notes:** announcement body/date retrieved. Used for release history, not as a substitute for normative requirements.

## E-S15 — Security and Privacy Controls for Information Systems and Organizations

- **Organization/author:** NIST / Joint Task Force.
- **URL:** [SP 800-53 Rev. 5 PDF](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf); [publisher record](https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final).
- **Date/version/status:** September 2020, including 2020-12-10 updates; final Rev. 5 PDF. Publisher record separately announces **Release 5.2.0 on 2025-08-27**. The full newer catalog was not inspected; the report identifies which edition supplied its passages.
- **Source type / primary-secondary:** government control catalog / primary.
- **Workstream/relevance:** E; separation of duties, audit failures/protection, known safe states, assurance tailoring.
- **Locators:** AC-5, printed p. 36; AU-5 including enhancements (4)/(5), printed pp. 68–70; AU-9, printed pp. 74–75; SC-24, printed p. 315. Publisher record's 2025 planning note gives the newer release status.
- **Verification notes:** cited control passages retrieved. The specific AC-5/AU-5/SC-24 controls were not listed as revised in the inspected 5.2.0 planning note; that does not replace a complete revision comparison. No assertion that control mapping establishes compliance or that all contexts require shutdown on audit failure.

## E-S16 — Defending CI/CD Environments: announcement verified, report body unverified

- **Organization:** CISA and NSA; CISA distribution through its official GovDelivery channel.
- **URLs:** [CISA release bulletin](https://content.govdelivery.com/accounts/USDHSCISA/bulletins/3627ec9); [linked NSA report PDF](https://media.defense.gov/2023/Jun/28/2003249466/-1/-1/0/CSI_DEFENDING_CI_ENVIRONMENTS.PDF).
- **Date/version/status:** announcement 2023-06-28 at 14:35 EDT; report search result identifies June 2023, but full report/version verification failed.
- **Source type / primary-secondary:** government release notice and technical report lead / primary, with report-body limitation.
- **Workstream/relevance:** E; potentially relevant government CI/CD containment guidance for later verification.
- **Locators:** bulletin title/date and release link only. No report page locators asserted.
- **Verification notes:** bulletin retrieved; repeated report fetches returned internal errors. **UNVERIFIED BODY — excluded as primary evidence for detailed controls.** Also attempted CISA's developer supply-chain guide PDF, whose body failed to retrieve; no claims from it were used. This records a coverage gap rather than treating search snippets as verified guidance.
