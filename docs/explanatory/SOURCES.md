> Explanatory mapping. The frozen SASDLC framework and control catalog govern security requirements. These examples and relationships do not establish implementation conformance.

# Sources and mapping provenance

Shared provenance for the three explanatory views and walkthrough. [Repository/source snapshot](README.md#snapshot-and-authority). All external sources below were read through public primary-source retrieval on **2026-09-28**; separate anonymous HTTP fetches returned 200 and produced [response-byte fingerprints](../../research/notes/post-wave3-mapping/source-fingerprints.json). The register records what each source supports, not a deployment endorsement.

Dynamic HTML hashes identify fetched bytes, including page framing; they are not product-version identifiers or proof that a service is implemented as described. No complete copyrighted lesson copies are retained. Publication dates are given only where displayed. “Not stated” is not a inferred date. Locators below are section titles in the inspected text; public page anchors may change.

## Internal authority and worked material

All internal entries use commit `1217dc05e801ae241b07d955f3005c154e7ea34f`, accessed 2026-09-28. File fingerprints are in [the entry manifest](../../research/notes/post-wave3-mapping/baseline-hashes.json). Publisher: SASDLC repository contributors. The entry revision includes older frozen material and newer Wave 3 research; the dates are not treated as one publication date.

<a id="repo-architecture"></a>
### REPO-ARCHITECTURE — Frozen Architecture v0.1

[FRAMEWORK](../../FRAMEWORK.md); [domains](../../framework/domains.md), [lifecycle](../../framework/lifecycle.md), [capability](../../framework/capability-levels.md), [assurance](../../framework/assurance-levels.md), [threat model](../../framework/threat-model.md). Locators: lifecycle stages/operational transitions; effective reach/new authorization; cumulative assurance; EEB definition and scope. Supports terminology and ownership across every TRAD, ANT, HVA and WALK record. Architecture freeze `7f57d0e`; actual bytes pinned in BASELINE. These are requirements/definitions, not observed protection.

<a id="repo-controls"></a>
### REPO-CONTROLS — Normative Control Catalog v0.1

[Authoritative controls](../../controls/controls.yaml), [schema](../../controls/control-schema.yaml), [human view](../../controls/CONTROL-CATALOG.md), [family map](../../controls/CONTROL-FAMILY-MAP.md), [conditional index](../../controls/catalog-index.yaml), [dependency view](../../controls/CONTROL-DEPENDENCY-GRAPH.md), [schema review](../../controls/CONTROL-CATALOG-SCHEMA-REVIEW.md), [derivation](../../research/notes/wave2/CONTROL-DERIVATION-LOG.md), [traceability](../../research/notes/wave2/CONTROL-TRACEABILITY.md), and [catalog freeze](../../controls/catalog-freeze.yaml). Locators: each exact control's statement, applicability, ownership, evidence and assurance; each index edge's condition. Freeze `5258fdd43110ebb9a43c8e8e47e6bc58fb925f3c`. Supports all row-to-control interpretations; the [reverse index](CONTROL-MAPPING-INDEX.md) enumerates exact uses. Illustrative role assignments and artifacts are not additional normative requirements. Family views under controls/families preserve original 16-family grouping.

<a id="repo-wave3"></a>
### REPO-WAVE3 — Composition validation and limitations

[Decision](../../research/notes/wave3/WAVE3-DECISION.md), [instruction recheck](../../research/notes/wave3/INSTRUCTION-RECHECK.md), [final review](../../research/notes/wave3/FINAL-COMPOSITION-RED-TEAM.md), [scenario register](../../research/notes/wave3/COMPOSITION-ATTACK-REGISTER.md), [coverage](../../composition/CONTROL-COMPOSITION-COVERAGE.md), [common roots](../../composition/COMMON-CAUSE-FAILURES.md), [usability](../../research/notes/wave3/HUMAN-USABILITY-REVIEW.md), [assessor threat model](../../assessment/ASSESSMENT-AGENT-THREAT-MODEL.md). Locators: X01–X25; CC01–CC17; F01–F08 closure/recheck; presentation recommendations. Supports selected scenarios in each reverse record, all HVA failure routes and WALK-01–09. These are constructed traces, finite simulations and editorial reviews; no runtime vendor exploitation or human usability study is claimed.

<a id="repo-profiles"></a>
### REPO-PROFILES — Human choices and four constructed targets

[Selection guide](../../profiles/PROFILE-SELECTION-GUIDE.md), [standard L1](../../profiles/standard-enterprise-l1.md), [hardened L2](../../profiles/hardened-enterprise-l2.md), [high-security L3](../../profiles/high-security-product-l3.md), [local L2](../../profiles/local-isolated-development.md). Locators: context/reach; all applicability decisions; conditional joins; evidence, burden and limits. Supports reader guide, HVA proportionality and WALK-01–09 scope. WALK release scope is a separate educational extension, not a modification or assurance result of the standard profile.

<a id="repo-assessment"></a>
### REPO-ASSESSMENT — Draft deployment-fact representation

[Guide](../../assessment/ASSESSMENT-GUIDE.md), [schema](../../assessment/assessment-schema.yaml), [standard synthetic instance](../../assessment/examples/standard-enterprise-l1.yaml), [high-security synthetic instance](../../assessment/examples/high-security-product-l3.yaml). Locators: scoped outcomes, evidence bindings, scope challenges and invalidation. Supports reader/assessor journey, reverse-index examples and explicit unknowns in WALK-02/09. Schema validity is not truth; target levels and narrow finite fixture support do not establish a supported workflow.

## External sources

<a id="anthropic-article"></a>
### ANTHROPIC-ARTICLE — The AI-native SDLC playbook

- **Publisher:** Anthropic / Louis Claxton. **Publication/update:** 2026-08-21. **Access:** 2026-09-28.
- **Source:** [The AI-native SDLC playbook](https://claude.com/blog/the-ai-native-sdlc-playbook). **Locator:** Six lifecycle-stage sections and linked playbook.
- **Mapped use:** All ANT rows; lifecycle comparison introduction.
- **Support and limits:** Workflow organization and repeated artifact-driven progression. No SASDLC equivalence, deployment validation or exhaustive security guarantee.
- **Snapshot SHA-256 (response bytes):** `5ce6bd168670b5c9cd6800321ba3aa3fe62222b25cb94d11c02622ced4021bbe`.

<a id="anthropic-course"></a>
### ANTHROPIC-COURSE — The AI-native SDLC playbook — course index

- **Publisher:** Anthropic / Claude Academy. **Publication/update:** Not stated. **Access:** 2026-09-28.
- **Source:** [The AI-native SDLC playbook — course index](https://academy.claude.com/courses/ai-native-sdlc-playbook). **Locator:** Stage 1–6 lesson list; Introduction; Closing.
- **Mapped use:** ANT inventory.
- **Support and limits:** Fourteen lessons including twelve practices; introduction and closing are framing resources. Rolling course, no immutable edition identifier stated.
- **Snapshot SHA-256 (response bytes):** `3af6d365b3f01373c915d93e891a5cc71166fa8a3bc1de938ab0d6dc44cd46c9`.

<a id="anthropic-security"></a>
### ANTHROPIC-SECURITY — How Anthropic secures its AI-native software development lifecycle

- **Publisher:** Anthropic / Jason Clinton. **Publication/update:** 2026-07-21. **Access:** 2026-09-28.
- **Source:** [How Anthropic secures its AI-native software development lifecycle](https://claude.com/blog/how-anthropic-secures-its-ai-native-software-development-lifecycle). **Locator:** Introduction; Plan; Code/review discussion.
- **Mapped use:** Anthropic comparison introduction; common-root interpretation beside ANT-REVIEW-01.
- **Support and limits:** Vendor describes its own hard access boundaries and review strategy. Claims of review diversity are not evidence of predicate-specific independence in a different deployment.
- **Snapshot SHA-256 (response bytes):** `07075bc3ad7f0357d6f5453134e3206fa0b07b2675f74cc7e8f2db6864d20c4b`.

<a id="claude-settings"></a>
### CLAUDE-SETTINGS — Settings files and precedence

- **Publisher:** Anthropic / Claude Code documentation. **Publication/update:** Not stated. **Access:** 2026-09-28.
- **Source:** [Settings files and precedence](https://code.claude.com/docs/en/settings). **Locator:** Settings precedence; Settings in cloud sessions; managed settings discussion.
- **Mapped use:** ANT-HOOKS-01 and gate-example limits.
- **Support and limits:** Current rolling documentation, not a version-pinned runtime specification. The lesson floor 2.1.193 is an example, not a verified feature matrix. Settings-reference retrieval failed because the tool reported a response over its size limit; no per-key claim depends on it.
- **Snapshot SHA-256 (response bytes):** `b8d4e5844e56f0626f71d69336dec3b1d9483967f4c085b03238e7a9325b4e21`.

<a id="nist-ssdf"></a>
### NIST-SSDF — Secure Software Development Framework (SSDF) Version 1.1: Recommendations for Mitigating the Risk of Software Vulnerabilities

- **Publisher:** NIST. **Publication/update:** February 2022; final landing page 2022-02-03. **Access:** 2026-09-28.
- **Source:** [Secure Software Development Framework (SSDF) Version 1.1: Recommendations for Mitigating the Risk of Software Vulnerabilities](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-218.pdf). **Locator:** SP 800-218, Table 1: printed pp. 5, 10–11, 14, 16; PDF pages 14, 19–20, 23, 25.
- **Mapped use:** TRAD-PLAN-01; TRAD-DESIGN-01/02; TRAD-TEST-01; TRAD-DEPLOY-01; TRAD-MAINTAIN-01.
- **Support and limits:** Inspected PO.1.1/PO.1.2, PW.1.1/PW.1.2, PW.7.1/PW.7.2, PS.2.1 and RV.1.1 task text in the publication. Related conventional practices only, not a compliance crosswalk or lifecycle equivalence.
- **Snapshot SHA-256 (response bytes):** `617746e553a9e2da49bfbd4eef0dfc3094758a39b869314e4173ac36605cde22`.

<a id="nist-project"></a>
### NIST-PROJECT — Secure Software Development Framework project

- **Publisher:** NIST. **Publication/update:** No new publication date used. **Access:** 2026-09-28.
- **Source:** [Secure Software Development Framework project](https://csrc.nist.gov/projects/ssdf). **Locator:** Project overview and New in Version 1.1.
- **Mapped use:** Traditional mapping version context.
- **Support and limits:** Project page refreshed as context. This mapping deliberately uses the cited final v1.1 publication; no different edition or community profile is silently adopted.
- **Snapshot SHA-256 (response bytes):** `dc5fa5d63b48bfbf08b26ec32c0c1e6258cbc682340ccf6d34c5d3c640980128`.

## Individual play sources

Publisher for each entry: **Anthropic, Claude Academy**. Access: **2026-09-28**. Publication/update date and immutable course version: **not stated**. Each linked source was read individually; common locators are **How to execute it** and **Governance considerations**, with additional locators noted below. Full source-practice paraphrases stay in the corresponding ANT row; SASDLC interpretation is labeled separately. Hashes identify the separately fetched response bytes.

<a id="ant-intent"></a>
### ANT-INTENT — Capture as intent.md

**URL:** [Capture as intent.md](https://academy.claude.com/courses/ai-native-sdlc-playbook/capture-intent). **Locators:** How to execute it; Governance considerations. **Mapped row:** [ANT-INTENT-01](ANTHROPIC-SDLC-TO-SASDLC.md#ant-intent-01); its conventional activity is [TRAD-PLAN-01](SDLC-TO-SASDLC.md#trad-plan-01). **Supports:** that row’s attributed practice and governance, not its SASDLC-derived enforcement conclusion. **Limit:** illustrative workflow guidance; actual configured/runtime coverage and assurance remain unassessed. **Fingerprint:** `b45cdb180aa8bf08f6493a7f54791c284c8c1f53752540cd07091ce4e3ca062c`.

<a id="ant-design"></a>
### ANT-DESIGN — Requirements and design

**URL:** [Requirements and design](https://academy.claude.com/courses/ai-native-sdlc-playbook/requirements-and-design). **Locators:** How to execute it; Governance considerations. **Mapped row:** [ANT-DESIGN-01](ANTHROPIC-SDLC-TO-SASDLC.md#ant-design-01); its conventional activity is [TRAD-DESIGN-02](SDLC-TO-SASDLC.md#trad-design-02). **Supports:** that row’s attributed practice and governance, not its SASDLC-derived enforcement conclusion. **Limit:** illustrative workflow guidance; actual configured/runtime coverage and assurance remain unassessed. **Fingerprint:** `78ace0fc60f9be356dbe4458e8b5d16ce0fb3abc37d059536be9c19db69905ed`.

<a id="ant-plan"></a>
### ANT-PLAN — Claude Code plan mode as the default starting point

**URL:** [Claude Code plan mode as the default starting point](https://academy.claude.com/courses/ai-native-sdlc-playbook/plan-mode). **Locators:** How to execute it; Governance considerations. **Mapped row:** [ANT-PLAN-01](ANTHROPIC-SDLC-TO-SASDLC.md#ant-plan-01); its conventional activity is [TRAD-BUILD-01](SDLC-TO-SASDLC.md#trad-build-01). **Supports:** that row’s attributed practice and governance, not its SASDLC-derived enforcement conclusion. **Limit:** illustrative workflow guidance; actual configured/runtime coverage and assurance remain unassessed. **Fingerprint:** `33ecfb76553c9f60c54eef0a7a36240190532f7606a1a4b84167a57bd5326bcf`.

<a id="ant-context"></a>
### ANT-CONTEXT — The CLAUDE.md

**URL:** [The CLAUDE.md](https://academy.claude.com/courses/ai-native-sdlc-playbook/claude-md). **Locators:** How to execute it; Governance considerations. **Mapped row:** [ANT-CONTEXT-01](ANTHROPIC-SDLC-TO-SASDLC.md#ant-context-01); its conventional activity is [TRAD-BUILD-01](SDLC-TO-SASDLC.md#trad-build-01). **Supports:** that row’s attributed practice and governance, not its SASDLC-derived enforcement conclusion. **Limit:** illustrative workflow guidance; actual configured/runtime coverage and assurance remain unassessed. **Fingerprint:** `9402320dfd6d143634040fe5ac53879de267a16efc0058dcf53a3bfc6124194d`.

<a id="ant-skills"></a>
### ANT-SKILLS — Skills as institutional knowledge

**URL:** [Skills as institutional knowledge](https://academy.claude.com/courses/ai-native-sdlc-playbook/skills-as-institutional-knowledge). **Locators:** How to execute it; Governance considerations. **Mapped row:** [ANT-SKILLS-01](ANTHROPIC-SDLC-TO-SASDLC.md#ant-skills-01); its conventional activity is [TRAD-DESIGN-02](SDLC-TO-SASDLC.md#trad-design-02). **Supports:** that row’s attributed practice and governance, not its SASDLC-derived enforcement conclusion. **Limit:** illustrative workflow guidance; actual configured/runtime coverage and assurance remain unassessed. **Fingerprint:** `db6c2299a55556189e5ad199115ed862bda13f10c4e5c864dd1440b2997f8099`.

<a id="ant-parallel"></a>
### ANT-PARALLEL — Parallel sessions and subagents

**URL:** [Parallel sessions and subagents](https://academy.claude.com/courses/ai-native-sdlc-playbook/parallel-sessions-and-subagents). **Locators:** How to execute it; Governance considerations; introductory session/subagent distinction. **Mapped row:** [ANT-PARALLEL-01](ANTHROPIC-SDLC-TO-SASDLC.md#ant-parallel-01); its conventional activity is [TRAD-PLAN-02](SDLC-TO-SASDLC.md#trad-plan-02). **Supports:** that row’s attributed practice and governance, not its SASDLC-derived enforcement conclusion. **Limit:** illustrative workflow guidance; actual configured/runtime coverage and assurance remain unassessed. **Fingerprint:** `4bd121bdf146bd333e1d2db9173dab5c2658da8dbd5e623ad2d94052bfa7e7d1`.

<a id="ant-feedback"></a>
### ANT-FEEDBACK — Give Claude a feedback loop

**URL:** [Give Claude a feedback loop](https://academy.claude.com/courses/ai-native-sdlc-playbook/give-claude-a-feedback-loop). **Locators:** How to execute it; Governance considerations. **Mapped row:** [ANT-FEEDBACK-01](ANTHROPIC-SDLC-TO-SASDLC.md#ant-feedback-01); its conventional activity is [TRAD-TEST-01](SDLC-TO-SASDLC.md#trad-test-01). **Supports:** that row’s attributed practice and governance, not its SASDLC-derived enforcement conclusion. **Limit:** illustrative workflow guidance; actual configured/runtime coverage and assurance remain unassessed. **Fingerprint:** `d66cc87a7a37c6c0cb3ccd8dfe93a07872e056b188f84adf36f8f65265dc21cd`.

<a id="ant-evals"></a>
### ANT-EVALS — Continuous evals in CI

**URL:** [Continuous evals in CI](https://academy.claude.com/courses/ai-native-sdlc-playbook/continuous-evals-in-ci). **Locators:** How to execute it; Governance considerations. **Mapped row:** [ANT-EVALS-01](ANTHROPIC-SDLC-TO-SASDLC.md#ant-evals-01); its conventional activity is [TRAD-TEST-01](SDLC-TO-SASDLC.md#trad-test-01). **Supports:** that row’s attributed practice and governance, not its SASDLC-derived enforcement conclusion. **Limit:** illustrative workflow guidance; actual configured/runtime coverage and assurance remain unassessed. **Fingerprint:** `0e2f6bf1d0ee2032fdde3d2a05df0487013ae17e97464b2818f4003d5e7fcefd`.

<a id="ant-review"></a>
### ANT-REVIEW — AI in the PR review loop

**URL:** [AI in the PR review loop](https://academy.claude.com/courses/ai-native-sdlc-playbook/ai-in-the-pr-review-loop). **Locators:** How to execute it; Governance considerations. **Mapped row:** [ANT-REVIEW-01](ANTHROPIC-SDLC-TO-SASDLC.md#ant-review-01); its conventional activity is [TRAD-TEST-01](SDLC-TO-SASDLC.md#trad-test-01). **Supports:** that row’s attributed practice and governance, not its SASDLC-derived enforcement conclusion. **Limit:** illustrative workflow guidance; actual configured/runtime coverage and assurance remain unassessed. **Fingerprint:** `c4834ac73af1a7e9906f1782d2f62b46dcc6e86c218b42046d739b8d5e3ef557`.

<a id="ant-hooks"></a>
### ANT-HOOKS — Hooks as approval gates

**URL:** [Hooks as approval gates](https://academy.claude.com/courses/ai-native-sdlc-playbook/hooks-as-approval-gates). **Locators:** How to execute it; Governance considerations; What it looks like; Managed settings for a regulated enterprise (example minimum 2.1.193). **Mapped row:** [ANT-HOOKS-01](ANTHROPIC-SDLC-TO-SASDLC.md#ant-hooks-01); its conventional activity is [TRAD-DEPLOY-01](SDLC-TO-SASDLC.md#trad-deploy-01). **Supports:** that row’s attributed practice and governance, not its SASDLC-derived enforcement conclusion. **Limit:** illustrative workflow guidance; actual configured/runtime coverage and assurance remain unassessed. **Fingerprint:** `3ba5c3dffb2ada59145c4ef312b1e57a27fff8c1fdaacf3d4158a318a71dfde7`.

<a id="ant-delivery"></a>
### ANT-DELIVERY — CI/CD integration and deployment

**URL:** [CI/CD integration and deployment](https://academy.claude.com/courses/ai-native-sdlc-playbook/ci-cd-integration-and-deployment). **Locators:** How to execute it; Governance considerations. **Mapped row:** [ANT-DELIVERY-01](ANTHROPIC-SDLC-TO-SASDLC.md#ant-delivery-01); its conventional activity is [TRAD-DEPLOY-01](SDLC-TO-SASDLC.md#trad-deploy-01). **Supports:** that row’s attributed practice and governance, not its SASDLC-derived enforcement conclusion. **Limit:** illustrative workflow guidance; actual configured/runtime coverage and assurance remain unassessed. **Fingerprint:** `24e4afb0954da1fc5a1484ca8ad2f2fb6c0f5390e29661693e1d9cbcc6466cfb`.

<a id="ant-metrics"></a>
### ANT-METRICS — Closing the loop on metrics

**URL:** [Closing the loop on metrics](https://academy.claude.com/courses/ai-native-sdlc-playbook/closing-the-loop-on-metrics). **Locators:** How to execute it; Governance considerations; Examples (response loop); ancillary Claude Tag sidebar is not separately mapped or relied on for product behavior. **Mapped row:** [ANT-METRICS-01](ANTHROPIC-SDLC-TO-SASDLC.md#ant-metrics-01); its conventional activity is [TRAD-MAINTAIN-01](SDLC-TO-SASDLC.md#trad-maintain-01). **Supports:** that row’s attributed practice and governance, not its SASDLC-derived enforcement conclusion. **Limit:** illustrative workflow guidance; actual configured/runtime coverage and assurance remain unassessed. **Fingerprint:** `befd86dc3134ef78199020ac17945cbf5b8bfa4c57fbd1b5fde64a25c77fa070`.

## Source refresh limits

All indispensable practice pages and the SSDF publication were accessible. No missing source requires fabricating a claim. The optional oversized settings-reference page is not used to validate any configuration key or version behavior. No source provides evidence for a deployed SASDLC profile. Product-specific enforcement would need a separately scoped assessment of its installed version, effective settings and actual routes.
