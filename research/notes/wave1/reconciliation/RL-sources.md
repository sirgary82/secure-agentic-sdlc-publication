# RL source register — LKDV continuity and related work

**Workstream:** reconciliation L. **Access and cutoff:** 2026-09-26 UTC, confirmed by live UTC clock during research. Local date was September 27. **Later observations:** none used. All URLs below are primary for their own content. LKDV material is author continuity evidence, never independent technical validation. Vendor statements are attributed descriptions, not verified implementation guarantees. No source was executed. Rolling HTML was not frozen to an immutable revision; publication dates do not establish that every current paragraph existed at first publication.

## RL-S01

- **Organization/byline:** LKDV blog; Ari Kouhia.
- **Title/canonical URL:** [The Hard Part: Things that look secure — but aren't](https://blog.lkdv.fi/the-hard-part-things-that-look-secure-but-arent/).
- **Publication/version/type:** April 6, 2026; mutable essay, no edition; prior work.
- **Inspection:** complete article HTML, through “Final thought,” retrieved with read-only curl after web failures; original visible date/byline read.
- **Claim locators:** sections on pinning, vaults, SHA pinning, scanners, least privilege, and compromise impact.
- **Limits:** independently unverified technical generalizations, incident references and effectiveness assertions. Used for continuity and wording critique only.

## RL-S02

- **Organization/byline:** LKDV blog; Ari Kouhia; article signs off “Gary.” No identity equivalence inferred.
- **Title/canonical URL:** [The Hard Part: When Your Guard Dog Becomes the Attack](https://blog.lkdv.fi/the-hard-part-when-your-guard-dog-becomes-the-attack/).
- **Publication/version/type:** March 30, 2026; mutable essay, no edition; prior work.
- **Inspection:** complete article HTML, including linked Annex references.
- **Claim locators:** “The real attack surface: CI/CD,” scanner/secrets/self-hosted-runner examples, TL;DR.
- **Limits:** incident population and mechanics not independently verified here. The article cannot validate its own security advice.

## RL-S03

- **Organization/byline:** LKDV blog; Ari Kouhia.
- **Title/canonical URL:** [Annex 1: Hardening your CI/CD trust model](https://blog.lkdv.fi/annex-1-hardening-your-ci-cd-trust-model/).
- **Publication/version/type:** March 30, 2026; mutable practical guidance, no edition; prior work.
- **Inspection:** full article, introductory note, numbered §§0–15, ecosystem examples, tier comparison and optional references.
- **Claim locators:** fundamentals note; §§1,6,8,11,13–15; “Baseline vs Advanced.”
- **Limits:** no experiments or audit; commands and universal thresholds are not endorsed. Its tiers are not SASDLC levels. The optional OWASP/CISA links were not newly inspected in this workstream.

## RL-S04

- **Publisher:** AI Dev Toolkit on sirgary82.github.io; supplied pack identifies it as LKDV prior work. Exact homepage has no personal byline.
- **Title/canonical URL:** [AI Dev Toolkit](https://sirgary82.github.io/ai-dev-toolkit/).
- **Date/version/type:** homepage displays March 12, 2026 update; living educational site, no immutable edition.
- **Inspection:** full exact homepage; relevant foundation page inspected separately as RL-S09. Track landing page opened for navigation, without using its individual guide contents as evidence.
- **Claim locators:** “Pick your path,” “What's in this toolkit?”
- **Limits:** no whole-site audit. Homepage GitHub link resolved to the Starlight site-generator repository, so it was not accepted as authorship or content-revision evidence.

## RL-S05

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

## RL-S06

- **Organization/byline:** Anthropic; Louis Claxton.
- **Title/canonical URL:** [The AI-Native SDLC playbook](https://claude.com/blog/the-ai-native-sdlc-playbook).
- **Publication/version/type:** August 21, 2026; mutable official workflow/adoption article, no edition. Same source as **B-S01**.
- **Inspection:** full available substantive article text, examples, tables and captions through “Resources and acknowledgments.”
- **Claim locators:** stage definitions; “Legacy systems”; “Hooks as approval gates”; “Managed settings”; “Recurring codebase scans.”
- **Differences from course:** dedicated recurring-scan content appears here; Academy gives a more explicit managed-hook installation explanation. Do not infer which changed first.
- **Limits:** no separately verified PDF or immutable publication snapshot. Product controls untested; linked technical documentation not comprehensively re-audited.

## RL-S07

- **Organization/byline:** Tenable; Mark Beblow, Staff Research Engineer, Audits and Compliance.
- **Title/canonical URL:** [Introducing the CyberAgents Exchange AI Inspector: Rigorous review for community-built AI](https://www.tenable.com/blog/ai-agent-security-openai-tenable-cyberagents-exchange-inspector).
- **Publication/version/type:** September 9, 2026; official methodology/announcement, rolling HTML.
- **Inspection/locators:** entire substantive article: review objectives; screening; all model-selection classes; conclusion. Dimensions and limitations are recorded in L notes.
- **Limits:** first-party description; no independent results, immutable review artifact, implementation audit or rollout confirmation.

## RL-S08

- **Organization/bylines:** Google Cloud; Andrés Lagar-Cavilla and Parthasarathy Ranganathan.
- **Title/canonical URL:** [Changing the game: Using agentic AI to secure infrastructure code](https://cloud.google.com/blog/topics/systems/using-ai-agents-to-secure-google-infrastructure/).
- **Publication/version/type:** September 18, 2026; first-party operational account, rolling HTML.
- **Inspection/locators:** entire article; opening scale claims; localized threat models; specialized triage; bug-fix agents; learnings. Architecture image pixels not inspected.
- **Limits:** reported metrics lack disclosed denominators, recall and independent evaluation. No equivalence between internal deployment and public Mantis established.

## RL-S09

- **Publisher:** AI Dev Toolkit, no personal page byline.
- **Title/canonical URL:** [Before You Start — Understanding AI Coding Tools](https://sirgary82.github.io/ai-dev-toolkit/foundations/before-you-start/).
- **Date/version/type:** displayed September 19, 2026 update; rolling educational guidance.
- **Inspection:** full article, glossary, verification/model-change sections, adoption progression and closing guidance, via web and direct public HTML.
- **Claim locators:** confident-error section; “Models change”; “What gradual progression means.”
- **Limits:** simplified explanations are not technical model specifications; no guide-wide empirical efficacy demonstrated. Current model names are not framework recommendations.

### Bounded retrieval and failed rediscovery log

1. **LKDV:** web opens returned cache miss/inaccessible errors; exact-title search rediscovered two entries, but snippets were insufficient. Sandbox curl failed DNS; escalated read-only curl succeeded. Initial BeautifulSoup extraction failed because the module was absent; standard-library extraction then returned all three full articles. No source files, repository state or experiments were changed.
2. **Anthropic:** web could not resolve the original share entry. Public HTTP resolution and landing HTML established the Academy URL. All fourteen course pages then opened. The blog was separately read; no shared-link-to-blog redirect is claimed. Neither course revision history nor its original publication date was found in the inspected pages; search stopped after resolving the exact course and comparing it with the blog.
3. **Tenable:** targeted search rediscovered the exact September 9 methodology. The opened article still described rollout prospectively. No completion of rollout was established; a claim of general availability is excluded. Repository/search listings were not treated as implementation or review-coverage evidence.
4. **Google:** broad scanning/triage searches initially surfaced SOC material and PageBreak. A targeted Mantis query located the September 18 infrastructure account, whose scope matches the pack. The September 2 introductory Mantis article timed out; it supplies no substantive claim here. PageBreak, SOC marketing, secondary reporting and uninspected Mantis repository descriptions were excluded from the evidence set.
