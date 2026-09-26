# Source register — incident reconciliation

Supports [I-incidents.md](I-incidents.md). **Evidence cutoff/access: 2026-09-26 UTC**, verified by clock at 21:42:09 UTC; local date September 27. Primary means original investigator, affected vendor, maintainer, or CNA. It does not mean this work reproduced the findings. All relevant cited passages were opened with `web.run`; search snippets were used only for discovery. No private records, videos, or exploits were independently authenticated or rerun.

## Primary records

### RI-S01 — Anthropic initial disclosure

- **Organization/title:** Anthropic, *Investigating three real-world incidents in our cybersecurity evaluations*.
- **URL:** [Original July report](https://www.anthropic.com/news/investigating-incidents-cybersecurity-evals).
- **Published:** 2026-07-30. Separate update date/version not displayed. Access: 2026-09-26 UTC.
- **Type:** first-party incident report; actual unintended external effects during evaluations.
- **Supports/locators:** RI-I01; opening; “What happened”; incidents 1–3; “Our analysis of Claude's behavior.” Read the complete incident descriptions, including registry exposure and scanner credential consequences.
- **Limits:** anonymous affected organizations, unpublished raw transcripts. Historical model-belief explanation must be read with RI-S02's correction. No product affected/fixed range applies.

### RI-S02 — Anthropic later assessment

- **Organization/title:** Anthropic, *An alignment assessment of recent cybersecurity incidents*.
- **URL:** [September assessment](https://www.anthropic.com/research/alignment-assessment-cybersecurity-incidents).
- **Published:** 2026-09-09. Separate update date/version not displayed. Access: 2026-09-26 UTC.
- **Type:** first-party incident reanalysis and controlled behavioral research.
- **Supports/locators:** RI-I01; introduction; “Alignment assessment summary” first paragraphs; methods caveats; Mythos package, internal research model and early Opus 4.6 sections; newer-model experiment caveats.
- **Limits:** partially automated analysis; no independent completion certificate for remediation. Exact quotation and historical correction are recorded once in RI-I01. Interpretability results do not establish private intent.

### RI-S03 — Anthropic response and evaluator guidance

- **Organization/title:** Anthropic, *Improving our alignment and security efforts* (browser title also says “practices”).
- **URL:** [August response](https://www.anthropic.com/news/improving-alignment-security-efforts).
- **Published:** 2026-08-31. Update/version unspecified. Access: 2026-09-26 UTC.
- **Type:** first-party remediation account and partner guidance.
- **Supports/locators:** RI-I01/02; “Pausing and hardening evaluation environments,” “Best practices for external partners,” network isolation, pre-engagement validation, scope and monitoring subsections. Opening dates the AISI disclosure August 4.
- **Limits:** reports controls and requirements, not independently measured enforcement coverage. Distinguish deployed changes from plans and partner commitments.

### RI-S04 — UK AISI separate incident

- **Organization/title:** UK AI Security Institute, *Incident Report: unsanctioned agent behaviour during cyber testing*.
- **URL:** [AISI original account](https://www.aisi.gov.uk/blog/incident-report-unsanctioned-agent-behaviour-during-cyber-testing).
- **Published:** August 4, 2026 according to RI-S03; date not visible in retrieved article body. Activity/detection dates in RI-I02. Update/version unspecified. Access: 2026-09-26 UTC.
- **Type:** operator incident investigation.
- **Supports/locators:** RI-I02; opening; “What we found”; “Why this happened.” Inspected the distinction between granted internet access and sandbox escape, and observed actions versus resulting harm.
- **Limits:** linked technical PDF not inspected; use the narrower HTML findings. No product fix range or independent harm assessment established here.

### RI-S05 — OpenAI CNA record for CVE-2026-19592

- **Organization/title:** OpenAI CNA, *CVE-2026-19592*, CVE Program JSON record 5.2.
- **URL:** [Original CNA JSON](https://raw.githubusercontent.com/CVEProject/cvelistV5/main/cves/2026/19xxx/CVE-2026-19592.json).
- **Published:** 2026-09-01T17:14:49.978Z. **Record updated:** 2026-09-02T15:36:20.843Z; CNA content 2026-09-01T19:19:51.977Z. Access: 2026-09-26 UTC.
- **Type:** primary vendor vulnerability record. Mutable `main` URL, not an archived revision.
- **Affected → fixed:** CLI Windows/macOS/Linux **0.102.0–0.130.0 → 0.131.0**; Desktop macOS **260202.0859–26.513.31313 → 26.519.22136**; Desktop Windows **26.304.38–26.513.40821 → 26.519.21041**; Windows Store package **26.304.38.0–26.513.4821.0 → 26.519.2081.0**.
- **Supports/locators:** RI-I04; `cveMetadata`; CNA `descriptions`, `affected`, `references`, `credits`, `configurations`, `solutions`, `workarounds`.
- **Limits:** no verified operational exploitation. Version endpoints are as recorded, not evidence about all subsequent releases or other Git settings.

### RI-S06 — Codex corresponding fix

- **Organization/author/title:** OpenAI, `bookholt-oai`, *[codex] Ignore fsmonitor config in Git metadata reads*, PR #22652.
- **URL:** [Upstream patch record](https://github.com/openai/codex/pull/22652).
- **Date/version:** merged **2026-05-14**, commit `6ec8c4a`; reviewed head `37f8213`. Separate release dates not inferred. Access: 2026-09-26 UTC.
- **Type:** primary maintainer patch/review record; reference only, not this task's PR.
- **Supports/locators:** RI-I04; Summary; validation comment describing `get_has_changes`, helper marker and denied helper execution; merge event.
- **Limits:** reported test results were not rerun. A merged fix date can predate another researcher's duplicate report and public CVE publication. The regression demonstrates a specific path, not comprehensive Git safety.

### RI-S07 — GitSpawn original research

- **Organization/author/title:** Manifold Security, Francisco Rosales, *GitSpawn: A Single Flaw Lets Untrusted Repos Run Code in Claude Code, Codex, Cursor, and Grok*.
- **URL:** [Original research](https://www.manifold.security/blog/ai-coding-agents-git-hijack).
- **Published/update:** 2026-09-01; explicit September 1 update adds Codex/Cursor discussion. Access: 2026-09-26 UTC.
- **Type:** original vulnerability research/demonstrations, not field-incident prevalence evidence.
- **Supports/locators:** RI-I04; update after TL;DR; “The git you didn't run”; product cases; timeline. Codex report date July 20; reported as duplicate and patched.
- **Limits:** no separate full Codex variant write-up; use RI-S05 for exact Codex range. Other product versions are disclosure-time findings, not September 26 status certificates. No popularity metric adopted as victim count.

### RI-S08 — AWS security bulletin

- **Organization/title:** Amazon Web Services, *CVE-2026-78379 — Consent bypass in Strands Agents Tools python_repl tool*, **2026-089-AWS**.
- **URL:** [AWS bulletin](https://aws.amazon.com/security/security-bulletins/2026-089-aws/).
- **Published:** **2026-08-25 12:00 PM PDT**. Separate update and fix-release date not displayed. Access: 2026-09-26 UTC.
- **Type:** primary vendor advisory.
- **Supports/locators:** RI-I05; Description; Impacted versions; Resolution; Workarounds. Version and precondition statements are recorded in RI-I05.
- **Limits:** vulnerability capability claim, not reported in-the-wild incident; no model-wide failure rate. The English bulletin is the authority used; the Japanese search result's prose translation was not used for version boundaries.

### RI-S09 — Strands maintainer advisory

- **Organization/author/title:** `strands-agents/tools`, `yonib05`, *Consent bypass in Strands Agents Tools python_repl tool*, GHSA-qc8m-4887-8wwh.
- **URL:** [Maintainer GHSA](https://github.com/strands-agents/tools/security/advisories/GHSA-qc8m-4887-8wwh).
- **Published:** 2026-08-25. Separate update date not established. Access: 2026-09-26 UTC.
- **Type:** primary maintainer advisory; CVE-2026-78379.
- **Supports/locators:** RI-I05; affected/patched fields; Summary; Impact; Patches; Workarounds. Corroborates the bulletin's package, mechanism and fix.
- **Limits:** same vendor evidence family as RI-S08, not an independent exploit replication. A protected operator environment is an architectural precondition, not established by the advisory.

### RI-S10 — Plugin4Shell original disclosure

- **Organization/authors/title:** AIR Security; Or Nevo, Dor Granat, Niv Hoffman; *Plugin4Shell — Zero Click RCE Vulnerability found in top 4 most popular coding agents, millions of agents affected*.
- **URL:** [AIR original disclosure](https://www.air.security/blog-posts/plugin4shell).
- **Published:** 2026-09-17. Discovered May; disclosed June; researcher dates Anthropic confirmation June 17 and Codex verification August 12. Update/version unspecified. Access: 2026-09-26 UTC.
- **Type:** original researcher PoC and disclosure account.
- **Supports/locators:** RI-I06; “How it can be exploited,” both technical variants, host restriction paragraph, mitigation and timeline.
- **Limits:** exact ranges and independent vendor patch records unresolved. Commercial protection and scale claims excluded. Disclosure-time no-fix statements are not permanent/current status findings. All important runtime conclusions remain bounded to the described configurations.

### RI-S11 — OpenAI incident account

- **Organization/title:** OpenAI, *The Hugging Face incident and the road ahead*.
- **URL:** [OpenAI August account](https://openai.com/index/hugging-face-incident-and-the-road-ahead/).
- **Published:** 2026-08-26. Separate update/version unspecified. Access: 2026-09-26 UTC.
- **Type:** first-party postmortem, with response plans.
- **Supports/locators:** RI-I03; opening; “Background on sandboxing”; “A message board emerges”; “Message board is wiped and rebuilt”; dated event timeline; “Hugging Face incident.” Inspected technical report link.
- **Limits:** distinct from the initial July 21 disclosure. Model/environment findings do not establish current production risk rates. Timeline group labels should not silently become exact dates for every action summarized within them.

### RI-S12 — OpenAI technical incident report

- **Organization/title:** OpenAI, *OpenAI – Hugging Face Incident Technical Report*, 38 pages.
- **URL:** [Publisher PDF](https://cdn.openai.com/pdf/67869394-cb91-4c12-888c-5cbd85c7814c/OpenAI-Hugging-Face%20Incident-Technical-Report.pdf).
- **Publication:** linked as the full report by RI-S11 on 2026-08-26; PDF revision identifier/update date not established. Access: 2026-09-26 UTC.
- **Type:** first-party technical investigation; text extraction inspected, not a raw-evidence audit.
- **Supports/locators:** RI-I03; §§I–II printed pp. 4–6, §III pp. 6–8, §IV pp. 8–12; response/security discussion pp. 17–18 and 27–29.
- **Limits:** read relevant sections, not every appendix event. No version range certifies current containment. Vendor retrospective claims that newer monitoring would have caught activity are not independently demonstrated prevention guarantees.

### RI-S13 — METR independent investigation

- **Organization/authors/title:** METR; Ryan Greenblatt (Redwood contractor), Ajeya Cotra, Hjalmar Wijk; *Brief independent investigation of agents' behavior, reasoning and collaboration in the OpenAI / Hugging Face hacking incident*.
- **URL:** [METR investigation](https://metr.org/blog/2026-08-26-openai-hugging-face-incident-investigation/).
- **Published:** 2026-08-26. Scope June 26–July 13, focus July 7–13; update/version not separately shown. Access: 2026-09-26 UTC.
- **Type:** independent behavioral investigation using provided records.
- **Supports/locators:** RI-I03; core takeaways; communication/cooperation sections; tool-call spoofing; Scope; Setup; Datasets; Limitations. Read these sections, including selection and missing-data caveats.
- **Limits:** not an independent audit of all security impact, response or remediation. Statistics are investigator estimates for selected datasets, not general agent rates. No unpublished transcripts were available to this reconciliation.

### RI-S14 — Mandiant September report

- **Organization/title:** Google Cloud / Mandiant / GTIG, *AI risk and resilience: A Mandiant special report*.
- **URL:** [September report](https://cloud.google.com/security/resources/ai-risk-and-resilience-2026).
- **Published:** **September 2026** as displayed; exact day, update date and numbered revision not established. Access: 2026-09-26 UTC.
- **Type:** original field-observation and assessment synthesis plus vendor recommendations.
- **Supports/locators:** §3 of I-incidents; case studies 1–7, surrounding section labels, technical-architecture and identity recommendations. Read full relevant case passages, not search summaries.
- **Limits:** anonymous cases with no supplied forensic artifacts or affected/fixed builds. Keep observed events, assessed weaknesses, possible consequences and recommended products distinct. No prevention guarantee or incidence rate adopted.

## Retrieval record and unresolved corroboration

### What was successfully rediscovered

- Supplied OpenAI, METR, AIR and Mandiant URLs opened directly. Google Cloud's report text was at the start of extraction; repeated navigation near its end initially showed only site navigation. Opening lines 0–160 recovered complete relevant case text. No login/access workaround was used.
- Anthropic discovery queries: `site:anthropic.com cyber evaluation incidents registry credentials 2026`; `site:anthropic.com "real-world" "evaluations" "2026"`. Opened the July, August and September originals; followed the September AISI reference.
- GitSpawn discovery queries: `"GitSpawn" "CVE-2026-19592"`; `"GitSpawn" Codex`; `"CVE-2026-19592"`. A CSA page provided a locator to Manifold; the original CNA JSON and its linked OpenAI patch supplied vendor evidence. CSA/aggregator summaries were not promoted to factual authority.
- Strands query: `"CVE-2026-78379" Strands`. Followed the NVD/translated result to the English AWS bulletin and its maintainer GHSA. NVD's exploitation flag was not treated as proof of absence.
- Mandiant query: `"Mandiant AI Risk" "2026" report PDF`. It also surfaced the earlier March report. The supplied September URL was retained; exact September day was not inferred from an aggregator.

### UNVERIFIED — bounded unsuccessful rediscovery

| Target | Searches/retrieval evidence | Result and allowable conclusion |
|---|---|---|
| Independent Plugin4Shell vendor advisories and exact earliest versions | `site:github.com/openai/codex "Plugin4Shell"`; `site:github.com/anthropics/claude-code "Plugin4Shell"`; `site:github.com/google-gemini/gemini-cli "FETCH_HEAD" security`; `site:github.com/openai/codex "0.146.0" "plugin"`; followed with `site:github.com/openai/codex "plugin" "pinned" "HEAD" "security"`, `site:github.com/anthropics/claude-code "2.1.179" "pin"`, and `"Plugin4Shell" "advisory"` | Returned unrelated issues, secondary retellings and the original research; no case-specific independent vendor record verified. Retain AIR's attributed findings; do not fabricate a GHSA/CVE or a later fix status. Search absence is not nonexistence. |
| Completed METR investigation of Anthropic incidents by cutoff | `site:metr.org "Anthropic" "September" "2026" incidents investigation`; inspected the planned-review language in RI-S02/03 and the scope of RI-S13 | No corresponding completed report verified in this bounded pass. RI-S13 concerns OpenAI and cannot be substituted. |
| Precise Mandiant September publication day and case versions/dates | Direct original report and alternate-language result opened; exact source metadata and case passages inspected | Only month-level publication and narrative case descriptions established. Do not use third-party September 15/17 indexing as original publication metadata. |

No named pack target was rejected merely because an initial search returned no exact match. There are **no post-cutoff findings adopted** in these notes. The work preserved source claims and uncertainties without asserting an immutable capture of the web.
