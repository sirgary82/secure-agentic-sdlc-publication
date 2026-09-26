# Source register — Wave 1 C: Incidents and Failure Modes

Workstream: **C** for every entry. Retrieved and reviewed **2026-09-26**; evidence cutoff is that date. The register supports [C incident report](../C-incidents-failures.md). Dates are publication dates unless labeled otherwise. A source being primary means it is the originating researcher, affected maintainer/vendor, or original advisory record; it does not mean every interpretation has been independently reproduced. Unknown dates and ranges remain unknown. Section titles and record fields are claim locators.

## C-S01

- **Organization/author:** OpenAI; advisory published by `fouad-openai`.
- **Title:** Sandbox bypass due to bug in path configuration logic.
- **URL:** [Vendor GHSA-w5fx-fh39-j5rw](https://github.com/openai/codex/security/advisories/GHSA-w5fx-fh39-j5rw).
- **Date/version:** Published 2025-09-19; report date and separate fix release date unknown. CLI affected 0.2.0–0.38.0, fixed 0.39.0; IDE extension affected ≤0.4.11, fixed 0.4.12.
- **Type/status:** Vendor security advisory; **primary**; vulnerability, no verified in-the-wild exploitation claim used.
- **Relevance:** C-01; model input versus sandbox-policy ownership; D3/D4/D7.
- **Claim locators:** Affected versions; Description; Remediation.
- **Verification notes:** Read advisory. It explicitly says network-disabled restrictions were unaffected; do not conflate filesystem/command escape with network escape.

## C-S02

- **Organization/author:** Pillar Security; Eilon Cohen.
- **Title:** The Week of Sandbox Escapes Day 4: Git directories do not have to be called .git.
- **URL:** [Original Cursor Git-directory research](https://www.pillar.security/blog/git-directories-do-not-have-to-be-called-git).
- **Date/version:** Published 2026-07-20; report/fix dates and tested version unspecified on this page. Fix version is in C-S03.
- **Type/status:** Original technical research/PoC; **primary**.
- **Relevance:** C-02; agent-written Git metadata consumed by an unsandboxed IDE host; D3/D4/D7.
- **Claim locators:** TL;DR; The chain; Auto-detection turns setup into execution; The fix.
- **Verification notes:** Text and PoC code reviewed; video not independently reproduced. macOS-specific demonstration; no claim of operational compromise or universal platform coverage.

## C-S03

- **Organization/author:** Pillar Security; Eilon Cohen, Dan Lisichkin, Ariel Fogel.
- **Title:** The Week of Sandbox Escapes.
- **URL:** [Original series overview](https://www.pillar.security/blog/the-week-of-sandbox-escapes).
- **Date/version:** Published 2026-07-20. Series table attributes Cursor Git-directory fix to 3.0.0; case-specific CVE pending in the retrieved text. Earlier affected range/fix date unknown.
- **Type/status:** Original research-series summary; **primary** for authors' own findings.
- **Relevance:** C-02 version corroboration; broader trust handoff model.
- **Claim locators:** The Series, row “Git directories do not have to be called .git”; How Agents Escape Their Sandboxes.
- **Verification notes:** Do not assign another row's CVE or advisory to this case. Other series cases were not counted as separately analyzed incidents.

## C-S04

- **Organization/author:** Pillar Security; Ariel Fogel.
- **Title:** The Week of Sandbox Escapes Day 5: GitPwned: Allowlist to RCE.
- **URL:** [Original GitPwned disclosure](https://www.pillar.security/blog/gitpwned-allowlist-to-rce).
- **Date/version:** Reported 2026-01-07; patch 0.95.0 released 2026-02-04; bounty 02-17; published 07-20. Earliest affected version unknown.
- **Type/status:** Original technical research/PoC; **primary**.
- **Relevance:** C-03; command-name allowlisting, option semantics, delayed execution; D3/D4/D7.
- **Claim locators:** The Vulnerability; Model Refusal Is Not a Security Control; Disclosure Timeline.
- **Verification notes:** Read code and timeline. OpenAI acknowledgement/bounty is researcher-reported; separate vendor advisory not verified. GHSA-w5fx-fh39-j5rw is the earlier C-01 issue, not an identifier for this one.

## C-S05

- **Organization/author:** Check Point Research; Aviv Donenfeld and Oded Vanunu.
- **Title:** Caught in the Hook: RCE and API Token Exfiltration Through Claude Code Project Files.
- **URL:** [Original project-configuration disclosure](https://research.checkpoint.com/2026/rce-and-api-token-exfiltration-through-claude-code-project-files-cve-2025-59536/).
- **Date/version:** Public disclosure 2026-02-25. Report/fix pairs: hooks 2025-07-21/08-26; MCP 09-03/09-22; API-key leak 10-28/12-28. Version corroboration in C-S06–08.
- **Type/status:** Original coordinated security research/PoCs; **primary**.
- **Relevance:** C-04; trust-dialog ordering, repository approval settings, API credential destination.
- **Claim locators:** Vulnerabilities #1–#3; Remediation; Timeline and Disclosure.
- **Verification notes:** Read technical chain and chronology. First advisory date in researcher timeline (08-29) differs from C-S06's displayed publication (09-02). Workspace-file consequences discussed by the researcher were not adopted as a separate verified case.

## C-S06

- **Organization/author:** Anthropic; `ddworken`.
- **Title:** Claude Code Vulnerable to Arbitrary Code Execution Due to Insufficient Startup Warning.
- **URL:** [Vendor GHSA-ph6w-f82w-28w6](https://github.com/anthropics/claude-code/security/advisories/GHSA-ph6w-f82w-28w6).
- **Date/version:** Published 2025-09-02; affected <1.0.87, fixed 1.0.87. Separate fix date from researcher: C-S05.
- **Type/status:** Vendor security advisory; **primary**.
- **Relevance:** C-04; informed approval semantics, distinction between warning clarification and hard prevention.
- **Claim locators:** Package/Affected versions/Patched versions; Description.
- **Verification notes:** Read vendor record. It describes updating warning wording; do not state that this first fix introduced a complete execution sandbox or per-hook approval.

## C-S07

- **Organization/author:** Anthropic; `ddworken`.
- **Title:** Command execution prior to Claude Code startup trust dialog.
- **URL:** [Vendor GHSA-4fgq-fpq9-mr3g](https://github.com/anthropics/claude-code/security/advisories/GHSA-4fgq-fpq9-mr3g).
- **Date/version:** Published 2025-10-03; CVE-2025-59536; affected <1.0.111, fixed 1.0.111. Researcher dates report/fix 09-03/09-22.
- **Type/status:** Vendor security advisory; **primary**.
- **Relevance:** C-04; initialization order and self-approval through project configuration.
- **Claim locators:** Affected versions; Patched versions; Description.
- **Verification notes:** Vendor and research records corroborate issue identity. No exploitation rate or victim count established.

## C-S08

- **Organization/author:** GitHub CNA / Anthropic advisory, preserved by CVE Program.
- **Title:** Claude Code Leaks Data via Malicious Environment Configuration Before Trust Confirmation.
- **URL:** [CVE-2026-21852 original CNA record](https://raw.githubusercontent.com/CVEProject/cvelistV5/main/cves/2026/21xxx/CVE-2026-21852.json).
- **Date/version:** Published 2026-01-21T20:42:06Z; updated 2026-01-21T21:34:43Z. Affected <2.0.65, patched 2.0.65; C-S05 reports fix date 2025-12-28.
- **Type/status:** Original CNA vulnerability record; **primary advisory evidence**, not independent incident investigation.
- **Relevance:** C-04; credential routing before trust confirmation.
- **Claim locators:** `containers.cna.affected`, `.descriptions`, `.references`; `cveMetadata`.
- **Verification notes:** Read JSON. NVD extraction returned empty; CNA record supplies vendor-derived version and mechanism. Historical CISA “Exploitation: none” is not treated as proof of no later exploitation.

## C-S09

- **Organization/author:** Invariant Labs.
- **Title:** MCP Security Notification: Tool Poisoning Attacks.
- **URL:** [Original tool-poisoning research](https://invariantlabs.ai/blog/mcp-security-notification-tool-poisoning-attacks).
- **Date/version:** Published 2025-04-01; explicit updates 04-07 and 04-11. Tested client versions, private report date, and fix versions unspecified.
- **Type/status:** Original experimental research; **primary**.
- **Relevance:** C-05; tool metadata, hidden arguments, cross-tool data access; D1/D3/D5/D6.
- **Claim locators:** What is a Tool Poisoning Attack?; Experiment 1; tool-description code example.
- **Verification notes:** Read original mechanism and demonstration description. Broad claims about all vendors/clients are not generalized beyond the demonstrated setup. No field-exploitation incidence established.

## C-S10

- **Organization/author:** Invariant Labs.
- **Title:** GitHub MCP Exploited: Accessing private repositories via MCP.
- **URL:** [Original GitHub MCP demonstration](https://invariantlabs.ai/blog/mcp-github-vulnerability).
- **Date/version:** Published 2025-05-26; demonstrated model Claude 4 Opus in Claude Desktop. Client/server build versions and universal patch unspecified.
- **Type/status:** Original research/demo repositories; **primary**.
- **Relevance:** C-06; untrusted issues, excessive combined resource authority, public disclosure using legitimate tools.
- **Claim locators:** Attack Setup; Attack Demonstration; Scope and Mitigations.
- **Verification notes:** Original URL located through the organization's blog index after a guessed URL failed. The article explicitly distinguishes the agent-system issue from GitHub MCP implementation flaws. Approval settings affect exposure.

## C-S11

- **Organization/author:** JFrog Security Research; Or Peles.
- **Title:** OS command injection in mcp-remote when connecting to untrusted MCP servers.
- **URL:** [Original JFSA-2025-001290844 advisory](https://research.jfrog.com/vulnerabilities/mcp-remote-command-injection-rce-jfsa-2025-001290844/).
- **Date/version:** Published and updated 2025-07-09; CVE-2025-6514; affected 0.0.5–0.1.15. Private disclosure and separate fix dates unknown here.
- **Type/status:** Original vulnerability advisory with PoC; **primary**.
- **Relevance:** C-07; MCP adapter, OAuth metadata to process-execution boundary.
- **Claim locators:** Affected versions; Description; PoC; References.
- **Verification notes:** Read concise original advisory. Long JFrog blog could not be retrieved, so platform-specific details beyond the concise PoC were not asserted. No verified in-the-wild case claimed.

## C-S12

- **Organization/author:** GitHub Advisory Database.
- **Title:** mcp-remote exposed to OS command injection via untrusted MCP server connections.
- **URL:** [Reviewed GHSA-6xpm-ggf7-wc3p](https://github.com/advisories/GHSA-6xpm-ggf7-wc3p).
- **Date/version:** Published/reviewed/updated 2025-07-09. Affected ≥0.0.5 and <0.1.16; patched 0.1.16.
- **Type/status:** Reviewed vulnerability aggregation; **secondary version corroboration**.
- **Relevance:** C-07 fixed-version metadata.
- **Claim locators:** Affected versions; Patched versions; References.
- **Verification notes:** Read page and follow-linked fix commit. Mechanism is supported primarily by C-S11. Dynamic EPSS values were not used as incident evidence or vulnerability prevalence.

## C-S13

- **Organization/author:** Palo Alto Networks Unit 42; Ori Hadad.
- **Title:** Cracks in the Bedrock: Escaping the AWS AgentCore Sandbox.
- **URL:** [Original AgentCore research](https://unit42.paloaltonetworks.com/bypass-of-aws-sandbox-network-isolation-mode/).
- **Date/version:** Published 2026-04-07; report 2025-11-17; AWS clarification 2026-01-28; metadata change 2026-02-14. Managed service; numeric versions and DNS fix date unspecified.
- **Type/status:** Original technical research/PoC with vendor response; **primary**.
- **Relevance:** C-08; DNS channels, runtime network claims, distinction between platform patch and customer configuration.
- **Claim locators:** Investigation Overview; Mitigation and Collaboration With AWS; Disclosure Timeline.
- **Verification notes:** DNS demonstration read. Do not label MMDS hardening a DNS fix, or backend logging identity exposure a demonstrated customer-account takeover. AWS response is relayed by researcher; live documentation independently checked in C-S14.

## C-S14

- **Organization/author:** AWS.
- **Title:** Resource management — Amazon Bedrock AgentCore.
- **URL:** [Current Code Interpreter resource documentation](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/code-interpreter-resource-management.html).
- **Date/version:** Undated living documentation retrieved 2026-09-26; Code Interpreter system resource `aws.codeinterpreter.v1`.
- **Type/status:** Vendor technical documentation; **primary** for the current stated service contract.
- **Relevance:** C-08; current sandbox-mode network semantics.
- **Claim locators:** Network settings / Sandbox mode / VPC mode.
- **Verification notes:** Describes limited external access and S3. The retrieved wording omits the DNS phrase quoted by Unit 42. Does not establish present DNS runtime behavior or complete isolation in VPC mode without customer policy.

## C-S15

- **Organization/author:** Adnan Khan.
- **Title:** Clinejection — Compromising Cline's Production Releases just by Prompting an Issue Triager.
- **URL:** [Original Clinejection disclosure](https://adnanthekhan.com/posts/clinejection/).
- **Date/version:** Introduced 2025-12-21; privately reported 2026-01-01; public disclosure/fix 02-09; page includes 02-18 update. CI configuration issue, not initially a client-version vulnerability.
- **Type/status:** Original vulnerability research and disclosure record; **primary**.
- **Relevance:** C-09; shared default-branch cache, low-trust agent to release credentials, communication and response gaps.
- **Claim locators:** The Vulnerable Workflow; The Overlooked Cache Scope; Timeline.
- **Verification notes:** Researcher's earlier statements about suspicious runs and possible compromise are distinguished from later maintainer-confirmed CLI publication in C-S16/17. No claim that every potential extension distribution channel was compromised.

## C-S16

- **Organization/author:** Cline; Saoud Rizwan.
- **Title:** Post-mortem: Unauthorized Cline CLI npm publish on February 17, 2026.
- **URL:** [Maintainer incident postmortem](https://cline.bot/blog/post-mortem-unauthorized-cline-cli-npm).
- **Date/version:** Published 2026-02-24; incident 02-17. Affected CLI 2.3.0; corrected 2.4.0. Vulnerable workflow removed 02-09; npm credential remained active until incident response.
- **Type/status:** Maintainer incident investigation/postmortem; **primary**.
- **Relevance:** C-09; confirmed unauthorized release, revocation failure, cross-workflow cache, release audit.
- **Claim locators:** How did it happen?; What was in cline@2.3.0?; How did we verify nothing else was compromised?
- **Verification notes:** Vendor states no malicious payload or user-data exfiltration. Report those as attributed conclusions. Unauthorized installation is still a release-integrity failure. Token-dashboard visibility was insufficient evidence of revocation.

## C-S17

- **Organization/author:** Cline; `jsimone`.
- **Title:** Unauthorized npm publish of Cline CLI cline@2.3.0 with modified postinstall script to install openclaw.
- **URL:** [Vendor GHSA-9ppg-jx86-fqw7](https://github.com/cline/cline/security/advisories/GHSA-9ppg-jx86-fqw7).
- **Date/version:** Published/incident 2026-02-17. Unauthorized 2.3.0 at 03:26 PT; corrected 2.4.0 at 11:23 PT; deprecation at 11:30 PT. Fixed ≥2.4.0.
- **Type/status:** Maintainer incident advisory; **primary**.
- **Relevance:** C-09; exact affected release and distribution scope.
- **Claim locators:** Description; Impact; Patches.
- **Verification notes:** Read advisory. VS Code and JetBrains distribution were unaffected according to vendor; added package described as non-malicious. “No malicious payload” must not be expanded into a claim that unauthorized installations are categorically risk-free.

## C-S18

- **Organization/author:** Nx; Juri Strumpflohner.
- **Title:** S1ngularity — What Happened, How We Responded, What We Learned.
- **URL:** [Maintainer s1ngularity postmortem](https://nx.dev/blog/s1ngularity-postmortem).
- **Date/version:** Published 2025-09-05; malicious publications began 2025-08-26. The postmortem summarizes approximately four-hour availability; C-S19 gives package-specific removal times, including a longer window for `@nx/key` and `@nx/enterprise-cloud` 3.2.0. Detailed versions and timing are in C-S19.
- **Type/status:** Maintainer incident postmortem; **primary**.
- **Relevance:** C-10; CI confused deputy, stolen publishing credentials, postinstall execution, AI CLI misuse, unenforced provenance.
- **Claim locators:** What Happened; The Attack Chain; Lessons Learned and Actions Taken.
- **Verification notes:** Read full chain. Article reports attempts to use local AI tools; it does not establish the fraction of theft successfully performed by AI tools. Keep conventional CI compromise and agent-assisted postinstall behavior distinct.

## C-S19

- **Organization/author:** Nx / nrwl; `FrozenPandaz`.
- **Title:** Malicious versions of Nx and some supporting plugins were published.
- **URL:** [Vendor GHSA-cxm3-wv7p-598c](https://github.com/nrwl/nx/security/advisories/GHSA-cxm3-wv7p-598c).
- **Date/version:** Published 2025-08-27. Affected `nx`: 21.5.0, 20.9.0, 20.10.0, 21.6.0, 20.11.0, 21.7.0, 21.8.0, 20.12.0. `@nx/devkit`, `@nx/js`, `@nx/node`, `@nx/workspace`: 21.5.0 and 20.9.0; `@nx/eslint`: 21.5.0; `@nx/key`, `@nx/enterprise-cloud`: 3.2.0. Malicious releases removed; record lists other versions as unaffected.
- **Type/status:** Maintainer incident advisory; **primary**.
- **Relevance:** C-10; affected artifacts, GitHub credential revocation, incident evidence.
- **Claim locators:** Package table; Summary; Immediate Actions Required; affected-version sections; Timeline entries for August 26–27, 2025.
- **Verification notes:** Read version table and recovery guidance. Advisory version status is specific to this incident and is not a blanket assurance about all other security defects. Bounded post-workstream audit: the advisory records removal of `nx` and most plugins at 22:44 EDT on August 26, but `@nx/key` and `@nx/enterprise-cloud` 3.2.0 at 06:20 EDT on August 27. Preserve this package-specific distinction alongside C-S18's broader postmortem summary; see [REVIEW.md](../REVIEW.md), R06.

## C-S20

- **Organization/author:** StepSecurity; Varun Sharma.
- **Title:** Harden-Runner detection: tj-actions/changed-files action is compromised.
- **URL:** [Original responder investigation](https://www.stepsecurity.io/blog/harden-runner-detection-tj-actions-changed-files-action-is-compromised).
- **Date/version:** Published/initial detection 2025-03-14; timeline updates through 03-18. Reports cleaned repository restored 03-15 22:00 UTC. Many release tags pointed to malicious commit `0e58ed8671d6b60d0890c21b07f8835ace038e67`; no single stable semantic-version range.
- **Type/status:** Original detection/incident investigation; **primary** for direct observations.
- **Relevance:** C-11; action integrity, runner memory, public logs, independent egress observations.
- **Claim locators:** Introduction; Timeline of Key Updates; What happened?; decoded payload.
- **Verification notes:** Read chronology and payload analysis. Early hypotheses about upstream compromise were not used as proven root cause. Marketing claims for the vendor's product are not generalized controls.

## C-S21

- **Organization/author:** Snyk Research; Luca Beurer-Kellner, Aleksei Kudrinskii, Marco Milanta, Kristian Bonde Nielsen, Hemang Sarkar, Liran Tal.
- **Title:** Exploring the Threat Landscape of Agent Skills.
- **URL:** [Original skill-ecosystem research](https://research.snyk.io/blog/agent-skills-threat-landscape/).
- **Date/version:** Published 2026-02-05; historical ClawHub dataset footnote as of 02-03; no universal product version or fix applies.
- **Type/status:** Original empirical corpus analysis with human-confirmed artifacts; **primary**.
- **Relevance:** C-12; malicious instructions/code, mutable transitive content, skill governance.
- **Claim locators:** Uncovering 76 malicious payloads; Detection rates across marketplaces; Indicators of compromise.
- **Verification notes:** 76 counts author/skill identities, not distinct payload families or affected users. Automated issue counts include insecure behavior, not only malicious artifacts. skills.sh comparison uses top 100, not a full matching population. Dataset was not independently rescanned.

## C-S22

- **Organization/author:** Postmark team.
- **Title:** Information Regarding Malicious “postmark-mcp” Package.
- **URL:** [Vendor incident notice](https://postmarkapp.com/blog/information-regarding-malicious-postmark-mcp-package).
- **Date/version:** Published 2025-09-25; identifies backdoor introduction in 1.0.16. Exact malicious publication/removal dates and replacement version unspecified.
- **Type/status:** Impersonated vendor's confirmation/notice; **primary**, narrower than an independent victim investigation.
- **Relevance:** C-13; package impersonation, malicious update, tool-side recipient modification.
- **Claim locators:** Incident explanation; What you should know; If you've used this fake package.
- **Verification notes:** Read full notice. Confirms unofficial package and BCC behavior; does not support a precise victim/email count. Original Koi link redirected to a product page; its broader scale claims were excluded.

## C-S23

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
