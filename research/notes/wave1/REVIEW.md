# Wave 1 — Bounded claim and provenance review

**Evidence cutoff and review date:** 2026-09-26 UTC. The review clock was checked at 21:15 UTC; the local date was September 27. **Status:** fourteen risk-selected claim groups checked against their cited primary sources. This is a source audit, not a second synthesis or a product assessment.

## Result

The sampled evidence supports the central distinctions used in Wave 1: model behavior does not establish an authorization boundary; build provenance has a limited claim; agent task authority needs explicit scope; and separate reviewers or tokens do not automatically supply independence or transitive revocation.

One definite bibliography error and an associated RFC section error were found in an early F source fragment. **Both were corrected in F's completed fragment before this review was finalized.** After C's independent completion, the reviewer applied an authorized package-specific qualification to Nx's exposure timing and added the direct postmortem citation to Cline's no-exfiltration statement. Both provenance repairs are resolved. SLSA Source L4's trusted-robot exception should remain visible whenever its review requirement is summarized. These findings do not overturn the sampled technical arguments.

The reviewer wrote this file and, following explicit coordinator authorization, corrected the Nx timing metadata in C-S18/C-S19 and made one citation-only edit to C-09 after C's independent completion. The report's statement, attribution, scope, and substantive conclusions are unchanged. F was not sent audit findings while its independent work was underway.

## Method and evidence meaning

- Read the full user assignment, `FRAMEWORK.md`, and `research/README.md`; selected claims from A–E and their source fragments. F's source fragment was sampled first; its completed report and revised fragment were checked later for consistency. B's completed playbook coverage note was also checked.
- Opened the primary pages, advisory fields, standards clauses, or PDF passages identified below with the web tool. Search snippets alone were not accepted. The sample prioritized precise versions, impact boundaries, standards status, and claims likely to influence synthesis.
- **Supported** means the opened source supports the report's stated claim and evidence class. It does not mean the source's experiment, incident investigation, or product guarantee was independently reproduced.
- **High confidence** below concerns correspondence between the report and the inspected source. **Qualified** means a wording, scope, citation, or source-conflict caveat is needed. No population-level confidence or effectiveness estimate is implied.
- Repeated independent reading of the same advisory or standard is additional inspection, not independent empirical evidence. Vendor advisories, researcher demonstrations, and maintainer postmortems retain their distinct origins. Multiple reports citing one source do not create multiple experiments.
- Candidate controls, assurance-level allocations, and proposed adversarial tests remain recommendations. This audit performed no sandbox escape, malicious package installation, cloud operation, OAuth transaction, revocation exercise, or enforcement test.

## Sampled claims

### R01 — Codex writable-root advisory

**Report/source:** C-01; C-S01. **Claim:** CLI 0.2.0–0.38.0 and IDE extension through 0.4.11 were affected; fixes were 0.39.0 and 0.4.12. Model-selected working directories could move the writable boundary, while network-disabled restrictions were unaffected.

**Primary locator:** OpenAI [GHSA-w5fx-fh39-j5rw](https://github.com/openai/codex/security/advisories/GHSA-w5fx-fh39-j5rw), “Affected versions,” “Patched versions,” “Description,” and “Remediation”; published September 19, 2025.

**Result — Supported; high confidence.** The advisory matches the versions, mechanism, and explicit network limitation. C appropriately limits effects to the Codex process's permissions and does not assert observed exploitation or current vulnerability. No correction.

### R02 — Cursor alternate Git-directory escape

**Report/source:** C-02; C-S02/C-S03. **Claim:** alternate Git metadata avoided a literal `.git/config` protection, then unsandboxed IDE Git discovery executed `core.fsmonitor`; the researcher reports a 3.0.0 fix.

**Primary locators:** Pillar's [original demonstration](https://www.pillar.security/blog/git-directories-do-not-have-to-be-called-git), “TL;DR,” “The chain,” and “The payload”; [series overview](https://www.pillar.security/blog/the-week-of-sandbox-escapes), corresponding “The Series” row.

**Result — Supported; high confidence in attribution.** The demonstration is macOS-specific; the version is stated in the series table. C does not invent an affected lower bound, patch date, case-specific CVE, or operational victim population. No correction. The series summary and detailed post are from the same researcher organization, not independent exploit replications.

### R03 — GitPwned version, timeline, and issue identity

**Report/source:** C-03; C-S04. **Claim:** command classification permitted a configuration write and later external-diff execution; disclosure January 7, 2026, patch 0.95.0 February 4, publication July 20.

**Primary locator:** Pillar's [GitPwned disclosure](https://www.pillar.security/blog/gitpwned-allowlist-to-rce), “TL;DR,” “Impact,” and “Disclosure Timeline.”

**Result — Supported; high confidence in attribution.** The exact timeline and fix match. C correctly treats vendor acknowledgment as researcher-reported. The primary post itself confusingly mentions the earlier GHSA near its opening; its timeline and conclusion distinguish the two issues. C correctly avoids assigning GHSA-w5fx-fh39-j5rw to GitPwned. Preserve that distinction; no correction.

### R04 — Three Claude Code startup/configuration issues

**Report/source:** C-04; C-S06–C-S08. **Claim:** the warning issue was fixed in 1.0.87, pre-consent execution in 1.0.111, and pre-consent API-key routing in 2.0.65; the first remedy clarified consent wording.

**Primary locators:** Anthropic [GHSA-ph6w-f82w-28w6](https://github.com/anthropics/claude-code/security/advisories/GHSA-ph6w-f82w-28w6) and [GHSA-4fgq-fpq9-mr3g](https://github.com/anthropics/claude-code/security/advisories/GHSA-4fgq-fpq9-mr3g), version fields and descriptions; [CVE-2026-21852 CNA record](https://raw.githubusercontent.com/CVEProject/cvelistV5/main/cves/2026/21xxx/CVE-2026-21852.json), `containers.cna.affected` and `.descriptions`.

**Result — Supported; high confidence.** The three version boundaries and distinct mechanisms match. The API-key record describes attacker-selected `ANTHROPIC_BASE_URL` before trust confirmation. The first advisory documents clearer warning text, not a new execution sandbox. No correction. The Check Point private-disclosure chronology was not independently re-audited in this sample.

### R05 — Cline release impact and failed revocation

**Report/source:** C-09; C-S16/C-S17. **Claim:** an exposed npm token survived a mistaken rotation and enabled unauthorized CLI 2.3.0 publication; 2.4.0 corrected it; IDE extensions were unaffected and the vendor reported no user-data exfiltration.

**Primary locators:** Cline's [postmortem](https://cline.bot/blog/post-mortem-unauthorized-cline-cli-npm), “How did it happen?” and “What was NOT affected?”; [maintainer advisory](https://github.com/cline/cline/security/advisories/GHSA-9ppg-jx86-fqw7), version fields, “Description,” and “Impact.”

**Result — Supported; citation refinement resolved; high confidence in attribution.** The postmortem explicitly explains the wrong-token deletion and reports no user data accessed or exfiltrated. The advisory supports versions, the unauthorized OpenClaw installation, and CLI-only scope, but does not itself state the no-exfiltration conclusion.

**Applied correction:** added C-S16, “What was NOT affected?”, alongside C-S17 at C-09's sentence about no malicious payload, data exfiltration, or affected IDE extension. The sentence and its vendor attribution are unchanged. This citation-only repair followed independent completion and explicit coordinator authorization; this audit did not inspect user systems or repeat the vendor's forensic comparisons.

### R06 — Nx s1ngularity versions and exposure duration

**Report/source:** C-10; C-S18/C-S19. **Claim:** malicious Nx releases bypassed the intended publishing path, ran secret-collection code, attempted local AI CLI use, and were removed. C-S18 summarizes roughly four hours of availability.

**Primary locators:** Nx's [postmortem](https://nx.dev/blog/s1ngularity-postmortem), “What Happened” and attack chain; [maintainer advisory](https://github.com/nrwl/nx/security/advisories/GHSA-cxm3-wv7p-598c), package/version fields and separate affected-version sections.

**Result — Main claim supported; timing qualified.** All eight listed `nx` versions and the supporting-package version lists match. The postmortem supports attempted AI-tool use; it does not quantify successful AI-assisted theft. It summarizes four-hour availability. The detailed advisory records `nx` and most plugins removed at 22:44 EDT, but `@nx/key` and `@nx/enterprise-cloud` 3.2.0 removed at 06:20 EDT after 18:32 publication.

**Applied correction:** C-S18's date/version field now attributes the four-hour summary and points to package-specific timing in C-S19. C-S19 now records the August 26 22:44 EDT removal versus the August 27 06:20 EDT removal for the two named packages, and links this review. The main C report required no duration correction.

**Confidence:** high that the primary sources differ in timing scope; the exact underlying incident chronology was not reconstructed. C's main report does not assert one universal four-hour window.

### R07 — AgentCore DNS and metadata remediation are distinct

**Report/source:** C-08; C-S13/C-S14. **Claim:** the researcher demonstrated DNS communication from Code Interpreter sandbox mode; February 14, 2026 concerned metadata-service hardening, not a demonstrated DNS fix.

**Primary locators:** Unit 42's [original research](https://unit42.paloaltonetworks.com/bypass-of-aws-sandbox-network-isolation-mode/), “Investigation Overview,” DNS PoC, “Mitigation and Collaboration With AWS,” and disclosure timeline; AWS [resource management](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/code-interpreter-resource-management.html), “Network settings.”

**Result — Supported; high confidence in source correspondence.** The research describes bidirectional DNS capability and a separate MMDSv2 change. AWS's accessed documentation allows limited AWS-service access, including S3. C correctly refrains from claiming a DNS patch date or current complete isolation. No correction. The research article's claimed April 7 publication date was not visible in the retrieved article body during this audit; this review confirms the mechanism and disclosure timeline, not that publication metadata independently.

### R08 — Anthropic playbook scope and actual hook logic

**Report/source:** B §2; B-S01. **Claim:** the playbook includes security governance and six connected stages; its worked production hook checks command text and an approval environment variable.

**Primary locator:** Anthropic [The AI-Native SDLC playbook](https://claude.com/blog/the-ai-native-sdlc-playbook), author/date, six-stage overview, “Legacy systems and the source of truth,” “Skills,” “Hooks as approval gates,” “And the gate itself,” managed-enterprise example, and recurring scans.

**Result — Supported; high confidence.** The page identifies Louis Claxton and August 21, 2026. The Bash hook tests for both `deploy` and `production`, then blocks when `RELEASE_APPROVAL` is empty. B's concern about alternative paths and unbound approval follows from source-code inspection; it is not a tested product exploit. The guide also discusses managed policy, external records, and conventional scanning, which B's completed report acknowledges. No correction. This reviewer sampled relevant passages; B's separate completed whole-article reading is its own coverage claim, not this reviewer's.

### R09 — SLSA v1.2 Build L3 limits

**Report/source:** A executive finding 5; D executive findings/§6; E §§2/9; A-S15, D-S03, E-S03.

**Primary locators:** SLSA [v1.2 Build requirements](https://slsa.dev/spec/v1.2/build-requirements), provenance table and “Isolated”; [release announcement](https://slsa.dev/blog/2025/11/announce-slsa-v1.2), November 24, 2025.

**Result — Supported; high confidence.** Build L1 lacks authenticity/accuracy requirements; L3 strengthens provenance protection and isolation. L3 still permits deliberately requested risky builds and is distinct from hermeticity. Dependencies remain best effort even though external parameters must be enumerated at L3. The reports properly avoid equating these levels with framework L1–L3 or treating provenance as behavioral safety. No correction. This is specification inspection, not conformance testing of a builder.

### R10 — SSDF final/draft status

**Report/source:** A executive finding 2; D executive finding 2; A-S01/A-S02, D-S02.

**Primary locator:** NIST [SSDF publications index](https://csrc.nist.gov/projects/ssdf/publications), publication table and update footer.

**Result — Supported; high confidence.** The index lists SSDF 1.1 final dated February 3, 2022; SSDF 1.2 / SP 800-218 Rev. 1 draft dated December 17, 2025; and SP 800-218A final dated July 26, 2024. Its footer says updated April 13, 2026. No correction. The draft's detailed added practices were outside this sample; using the final version as a baseline is a framework recommendation.

### R11 — Government task-scoped agent authorization

**Report/source:** A executive finding 3 and government comparison; A-S23.

**Primary locator:** ASD [Guidelines for software development](https://www.cyber.gov.au/business-government/asds-cyber-security-frameworks/ism/cyber-security-guidelines/guidelines-for-software-development), “Excessive agency,” ISM-2157, Revision 0, updated Sep-26; adjacent ISM-2156/2158/2159.

**Result — Supported; high confidence.** ISM-2157 explicitly combines invoking-user access with agent-specific task authorization and takes the minimum of both. Adjacent controls address least capability, continued distrust of processed external content, and central tool/request/output logs. A's conclusion that inherited user identity is insufficient follows from this text. No correction. The page's Australian applicability does not make it a universal commercial obligation or demonstrate implementation effectiveness.

### R12 — OAuth delegation, revocation, and corrected bibliography

**Report/source:** E §2/E-S10; F §2/F-S09.

**Primary locator:** IETF [RFC 8693](https://www.rfc-editor.org/rfc/rfc8693.html), author block, §§1.1, 2.1, 4.1, 5, and Authors' Addresses.

**Result — Semantics supported; draft metadata corrected.** Delegation preserves a distinct actor; exchange does not automatically propagate revocation. Nested prior `act` entries are history, excluded from resource-server access decisions. Stronger attenuation and descendant cancellation are additional design recommendations.

The early F-S09 author list was wrong and mislabeled §6 as Security Considerations. The completed fragment now correctly names Michael B. Jones, Anthony Nadalin, Brian Campbell (editor), John Bradley, and Chuck Mortimore, and points to §5. E-S10 names the same authors, omitting only Jones's middle initial. **No outstanding correction; high confidence.** This is protocol-text inspection, not an OAuth deployment test.

### R13 — High-assurance independence

**Report/source:** E §2/§8; E-S13. **Claim:** NASA IV&V distinguishes technical, managerial, and financial independence and evaluates nominal and off-nominal behavior.

**Primary locator:** [NASA-STD-8739.8B](https://standards.nasa.gov/sites/default/files/standards/NASA/B/0/NASA-STD-87398RevB.pdf), title page; §4.4.1.1–4.4.1.7, document pp. 48–49; §4.4.2.42, p. 55.

**Result — Supported; high confidence.** The document is approved September 8, 2022. Technical independence excludes involvement in development; managerial independence protects assessment choices/reporting; financial independence protects funding from development-group pressure. It also calls for risk/resource tailoring. E appropriately treats adaptation to agent review as a recommendation and does not claim that a second model satisfies NASA IV&V or establishes a numerical independence threshold. No correction.

### R14 — SLSA Source L4 review binding and exception

**Report/source:** D §2; D-S05. **Claim:** Source L4 adds two-party agreement and review bound to the final revision and context.

**Primary locator:** SLSA [v1.2 Source requirements](https://slsa.dev/spec/v1.2/source-requirements), “Two-party review.”

**Result — Supported with material scope caveat; high confidence.** The normal requirement uses two or more trusted persons, covers the final revision, and binds approval to context. The same clause permits an organization to grant a Trusted Robot a perpetual policy exception. It also allows well-understood automatic merges.

**Integration wording:** “Source L4 specifies final-revision/context-bound two-party review, with explicitly permitted organization-authorized Trusted Robot exceptions.” D's stronger proposed restriction on standing bypasses is a separate framework recommendation. Neither Source L4 nor this audit establishes that every change receives two independent human reviews.

## Integration actions and limits

1. **Resolved:** RFC 8693 author list and security-section locator in F-S09 now match the primary source. Preserve the corrected metadata in the consolidated register.
2. **Applied source correction:** C-S18/C-S19 now contain R06's timing qualification. Carry it into the consolidated source register without suppressing the primary-source discrepancy.
3. **Resolved citation refinement:** C-09 now cites C-S16 directly for the vendor's no-exfiltration statement, as described in R05.
4. **Synthesis caveat:** preserve R14's trusted-robot exception wherever Source L4 becomes evidence for independent approval. Keep the framework's stronger choices labeled as recommendations.

This is a purposive sample, not exhaustive validation of every citation, bibliography field, candidate control, or source. Unchecked areas include most OWASP mappings, platform policy precedence, MCP implementations, other named incidents, empirical study methods, and the complete standards revisions. No source archive or content hash was created by this reviewer; rolling pages remain access-date observations. Publication dates were not inferred from crawl ages. The synthesis and final source-register integration were not yet available for a complete consistency review when this file was written.

No sampled claim requires abandoning the Wave 1 synthesis. That conclusion is bounded by the source sample and does not certify the framework, any product, or any deployed control.
