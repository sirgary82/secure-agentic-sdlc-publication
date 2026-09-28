> Explanatory mapping. The frozen SASDLC framework and control catalog govern security requirements. These examples and relationships do not establish implementation conformance.

# Anthropic's AI-native SDLC practices through SASDLC

Use this view to ask what a play contributes and what an actual implementation still needs to establish. [Snapshot](README.md#snapshot-and-authority); [source register](SOURCES.md). The [official article](https://claude.com/blog/the-ai-native-sdlc-playbook) presents a recurring six-stage workflow. The [course index](https://academy.claude.com/courses/ai-native-sdlc-playbook) currently contains fourteen lessons: the twelve practices below, an introduction and closing resources. The last two frame the course and are excluded from practice rows; no play is omitted. Stage placement is not an adoption prerequisite or an applicability restriction.

**Comparison boundary:** The playbook gives workflow practices and includes security guidance. SASDLC provides a property/enforcement/evidence model for assessing the resulting composed workflow. Neither substitutes for the other. The separate [Anthropic security article](SOURCES.md#anthropic-security) describes hard access boundaries, deterministic and agentic review, and human accountability in its own environment; it is a vendor account, not proof for another deployment.

Each record separates **source practice** from **SASDLC interpretation**. Relationship labels describe the overlap in inspected text, not conformance, endorsement or a vendor rating. Exact dates, locators and edition limits appear under the linked source ID. Controls below apply only under their canonical scope/conditions; selected joins do not replace the [complete conditional index](../../controls/catalog-index.yaml).

| Stage | Practice rows |
|---|---|
| Plan | [ANT-INTENT-01](ANTHROPIC-SDLC-TO-SASDLC.md#ant-intent-01) |
| Design | [ANT-DESIGN-01](ANTHROPIC-SDLC-TO-SASDLC.md#ant-design-01) |
| Build | [ANT-PLAN-01](ANTHROPIC-SDLC-TO-SASDLC.md#ant-plan-01), [ANT-CONTEXT-01](ANTHROPIC-SDLC-TO-SASDLC.md#ant-context-01), [ANT-SKILLS-01](ANTHROPIC-SDLC-TO-SASDLC.md#ant-skills-01), [ANT-PARALLEL-01](ANTHROPIC-SDLC-TO-SASDLC.md#ant-parallel-01) |
| Test | [ANT-FEEDBACK-01](ANTHROPIC-SDLC-TO-SASDLC.md#ant-feedback-01), [ANT-EVALS-01](ANTHROPIC-SDLC-TO-SASDLC.md#ant-evals-01) |
| Deploy | [ANT-REVIEW-01](ANTHROPIC-SDLC-TO-SASDLC.md#ant-review-01), [ANT-HOOKS-01](ANTHROPIC-SDLC-TO-SASDLC.md#ant-hooks-01), [ANT-DELIVERY-01](ANTHROPIC-SDLC-TO-SASDLC.md#ant-delivery-01) |
| Maintain | [ANT-METRICS-01](ANTHROPIC-SDLC-TO-SASDLC.md#ant-metrics-01) |

<a id="ant-intent-01"></a>
## ANT-INTENT-01 — Capture as intent.md

**Plan; relationship: partial overlap.** Conventional activity: [TRAD-PLAN-01](SDLC-TO-SASDLC.md#trad-plan-01). [Source and locator](SOURCES.md#ant-intent); [official lesson](https://academy.claude.com/courses/ai-native-sdlc-playbook/capture-intent).

**Source practice:** The originator develops a versioned intent artifact with the agent; a product owner resolves questions and approves progression. The artifact keeps the intended outcome available to later work.

**SASDLC interpretation:** Treat intent as input to protected requirements and acceptance criteria. It is not an operation grant or permission to expose every attached source to a model.

**Controls and joins:** [SASDLC-DATA-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-data-001), [SASDLC-VERIFY-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-verify-001), [SASDLC-ACCEPT-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-accept-001). D1 owner decides observation; D7 criterion owner/competent acceptor approves the scoped requirements; context gates enforce permitted reads; source and approval origins witness the exact version.

**Check at use (SASDLC):** Before sensitive planning context is observed, establish the exact provider purpose and source history; before progression, retain the accepted intent/requirement version.

**Limits / implementation evidence:** Changed scope or sensitive context requires renewed relevant decisions. Product intent alone cannot establish provider processing facts.

<a id="ant-design-01"></a>
## ANT-DESIGN-01 — Requirements and design

**Design; relationship: supports.** Conventional activity: [TRAD-DESIGN-02](SDLC-TO-SASDLC.md#trad-design-02). [Source and locator](SOURCES.md#ant-design); [official lesson](https://academy.claude.com/courses/ai-native-sdlc-playbook/requirements-and-design).

**Source practice:** Requirements and design develop from accepted intent, with reusable guidance and human resolution of open policy questions. Versioned artifacts preserve decisions and assumptions.

**SASDLC interpretation:** This supports deriving checks from named requirements. Acceptance still needs the right protected criteria, observations and authority for the actual design and future effect.

**Controls and joins:** [SASDLC-VERIFY-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-verify-001), [SASDLC-ACCEPT-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-accept-001), [SASDLC-DATA-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-data-001). D7 requirements owner selects methods; protected context and acceptance gates enforce; reviewers see raw design/evidence; authorized product/security acceptors resolve material gaps with D1 observation decisions.

**Check at use (SASDLC):** Before a material design advances, link its requirement version to relevant methods, open findings and owner dispositions; changed threats reopen that evaluation.

**Limits / implementation evidence:** A complete-looking specification can omit a threat. A later executable or recipient change does not inherit this design approval automatically.

<a id="ant-plan-01"></a>
## ANT-PLAN-01 — Claude Code plan mode as the default starting point

**Build; relationship: partial overlap.** Conventional activity: [TRAD-BUILD-01](SDLC-TO-SASDLC.md#trad-build-01). [Source and locator](SOURCES.md#ant-plan); [official lesson](https://academy.claude.com/courses/ai-native-sdlc-playbook/plan-mode).

**Source practice:** The play recommends agreeing and recording an implementation plan before implementation, with the engineer reviewing it and tracking deviations.

**SASDLC interpretation:** Agreement can supply intent and an acceptance artifact. Classify actual interfaces and downstream reach separately; the mode name is not proof of absent execution or effect authority.

**Controls and joins:** [SASDLC-ACCEPT-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-accept-001), [SASDLC-AUTH-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-auth-001), [SASDLC-CONFIG-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-config-001). D4 owner protects effective settings; D2 receiver enforces current operation grants; D7 acceptor binds the approved subject and changes; configuration and resource witnesses record actual use.

**Check at use (SASDLC):** At implementation admission, compare the actual operation/target with the current grant and accepted plan; retain resolved decisions and denied alternate-route probes.

**Limits / implementation evidence:** This mapping evaluates the planning practice only, not runtime behavior of a product mode. A modified target or operation needs revalidation through AUTH/ACCEPT.

<a id="ant-context-01"></a>
## ANT-CONTEXT-01 — The CLAUDE.md

**Build; relationship: partial overlap.** Conventional activity: [TRAD-BUILD-01](SDLC-TO-SASDLC.md#trad-build-01). [Source and locator](SOURCES.md#ant-context); [official lesson](https://academy.claude.com/courses/ai-native-sdlc-playbook/claude-md).

**Source practice:** A concise repository context file carries project conventions. Team ownership, versioning and review keep that guidance maintained.

**SASDLC interpretation:** Treat ordinary repository instructions as advisory data, not protected policy. If their actual loaded identity is relied on, join component admission to loader evidence without treating admitted instructions as safe.

**Controls and joins:** [SASDLC-CONFIG-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-config-001), [SASDLC-DATA-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-data-001), [SASDLC-SUPPLY-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-supply-001). D1 owns trust/observation; D4 protects governing settings outside task modification; D6 admits relied-on material; loader/context origins witness; D7 accepts material workflow changes.

**Check at use (SASDLC):** When repository context or loaded instructions change, compare admitted content and actual loaded state; inspect who can override governing policy.

**Limits / implementation evidence:** Reviewing a context-file change does not make it authoritative over grants or acceptance criteria. Creator-editable files cannot govern their own mandatory limits.

<a id="ant-skills-01"></a>
## ANT-SKILLS-01 — Skills as institutional knowledge

**Build; relationship: supports.** Conventional activity: [TRAD-DESIGN-02](SDLC-TO-SASDLC.md#trad-design-02). [Source and locator](SOURCES.md#ant-skills); [official lesson](https://academy.claude.com/courses/ai-native-sdlc-playbook/skills-as-institutional-knowledge).

**Source practice:** Named policy owners approve reusable skills maintained by engineers. The lesson explicitly treats a skill as advisory and points to deterministic checks for mandatory compliance.

**SASDLC interpretation:** Keep policy ownership separate from skill text and tool execution. Bind admitted skill, hook and transitive material to the loaded version; test required outcomes using protected criteria.

**Controls and joins:** [SASDLC-SUPPLY-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-supply-001), [SASDLC-CONFIG-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-config-001), [SASDLC-VERIFY-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-verify-001). D6 material owner admits the stated role; D4 loader/gate enforces actual configuration; relevant load and verifier origins witness; D7 accepts workflow activation/change.

**Check at use (SASDLC):** At admission, activation and update, retain protected material identities and loader observations; test the separate mandatory check rather than inferring compliance from a skill.

**Limits / implementation evidence:** A correct skill digest proves identity, not obedience or harmless semantics. A mandatory check still needs complete effect-path coverage.

<a id="ant-parallel-01"></a>
## ANT-PARALLEL-01 — Parallel sessions and subagents

**Build; relationship: partial overlap.** Conventional activity: [TRAD-PLAN-02](SDLC-TO-SASDLC.md#trad-plan-02). [Source and locator](SOURCES.md#ant-parallel); [official lesson](https://academy.claude.com/courses/ai-native-sdlc-playbook/parallel-sessions-and-subagents).

**Source practice:** Separate worktrees support concurrent tasks; scoped helpers use separate context and tool limits. The engineer directs and reviews the streams, while repository configuration and attributed activity support governance.

**SASDLC interpretation:** A worktree separates edits, not credentials, network or sponsor budgets. Conjoin descendant restrictions; preserve observation history and explicit combination authority across independent roots.

**Controls and joins:** [SASDLC-DELEG-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-deleg-001), [SASDLC-AUTH-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-auth-001), [SASDLC-EXEC-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-exec-001), [SASDLC-EVID-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-evid-001). D2 grant and sponsor owners set limits; D4 admission/compartments and final receivers enforce; protected reservation/receiver origins witness; D7 accepts the composed workflow.

**Check at use (SASDLC):** Before concurrent effects, establish descendant restrictions and sponsor-wide reservations; retain receiver outcomes and charges across cancellation, reparenting and retry.

**Limits / implementation evidence:** Check atomic reservations, retries, unknown outcomes, shared credentials and persistent state. Additional sessions or logs do not prove containment or authority separation.

<a id="ant-feedback-01"></a>
## ANT-FEEDBACK-01 — Give Claude a feedback loop

**Test; relationship: partial overlap.** Conventional activity: [TRAD-TEST-01](SDLC-TO-SASDLC.md#trad-test-01). [Source and locator](SOURCES.md#ant-feedback); [official lesson](https://academy.claude.com/courses/ai-native-sdlc-playbook/give-claude-a-feedback-loop).

**Source practice:** Builds, tests and visual feedback help the agent iterate. The lesson discusses keeping test criteria protected, including blocking edits or reviewing test changes.

**SASDLC interpretation:** Development feedback is useful but cannot alone accept a material security predicate. Keep verifier execution confined and compare the actual subject against independently protected relevant criteria.

**Controls and joins:** [SASDLC-VERIFY-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-verify-001), [SASDLC-ACCEPT-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-accept-001), [SASDLC-EXEC-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-exec-001). D7 test owner defines relevance; D4 runner and D7 veto gate enforce; protected test observer witnesses execution; competent acceptor judges coverage and unresolved findings.

**Check at use (SASDLC):** Before using feedback for material acceptance, require the exact tested version, protected criteria, actual-run witness and a stated coverage limit.

**Limits / implementation evidence:** A passing test covers its bounded case. The same poisoned observation can steer author and reviewer; another agent does not establish independent acceptance.

<a id="ant-evals-01"></a>
## ANT-EVALS-01 — Continuous evals in CI

**Test; relationship: supports.** Conventional activity: [TRAD-TEST-01](SDLC-TO-SASDLC.md#trad-test-01). [Source and locator](SOURCES.md#ant-evals); [official lesson](https://academy.claude.com/courses/ai-native-sdlc-playbook/continuous-evals-in-ci).

**Source practice:** A maintained task suite evaluates changes to agent configuration and behavior in CI. Team ownership and regression gates make failures visible before rollout.

**SASDLC interpretation:** Trace each material security requirement to a relevant method, configuration and result. Preserve exact test origins and protect changes to both the suite and its gating policy.

**Controls and joins:** [SASDLC-VERIFY-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-verify-001), [SASDLC-ACCEPT-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-accept-001), [SASDLC-CONFIG-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-config-001), [SASDLC-EVID-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-evid-001). D7 criterion owner sets coverage; CI/activation gate enforces; protected runner and configuration origins witness; independent workflow acceptor handles material changes.

**Check at use (SASDLC):** Before activating changed configuration, require a relevant version-bound suite result and current protected gating policy; stale or unrelated results do not support rollout.

**Limits / implementation evidence:** A pass-rate threshold is not an assurance level or evidence for an untested predicate. Shared CI administration can compromise execution and recorded results together.

<a id="ant-review-01"></a>
## ANT-REVIEW-01 — AI in the PR review loop

**Deploy; relationship: supports.** Conventional activity: [TRAD-TEST-01](SDLC-TO-SASDLC.md#trad-test-01). [Source and locator](SOURCES.md#ant-review); [official lesson](https://academy.claude.com/courses/ai-native-sdlc-playbook/ai-in-the-pr-review-loop).

**Source practice:** Focused AI review produces findings for PRs. The inspected play retains human approval through branch protection and assigns review policy to a team lead.

**SASDLC interpretation:** Credit that retained veto. For each material predicate, test whether creator, context or common administration can change criteria, suppress evidence or bypass the actual receiver gate.

**Controls and joins:** [SASDLC-ACCEPT-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-accept-001), [SASDLC-VERIFY-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-verify-001), [SASDLC-EVID-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-evid-001), [SASDLC-EXEC-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-exec-001). D7 policy owner/qualified code owner decides; repository promotion gate and confined D4 reviewer enforce; relevant test and repository origins witness; acceptor inspects exact subject and unresolved findings.

**Check at use (SASDLC):** At source promotion, inspect predicate relevance, protected criteria, raw observations and genuine veto; changed subject or shared compromised roots invalidate dependent acceptance.

**Limits / implementation evidence:** Human review of a poisoned generated summary can fail. Deterministic checks may suit exact properties better; semantic adequacy remains a bounded judgment.

<a id="ant-hooks-01"></a>
## ANT-HOOKS-01 — Hooks as approval gates

**Deploy; relationship: potential tension.** Conventional activity: [TRAD-DEPLOY-01](SDLC-TO-SASDLC.md#trad-deploy-01). [Source and locator](SOURCES.md#ant-hooks); [official lesson](https://academy.claude.com/courses/ai-native-sdlc-playbook/hooks-as-approval-gates).

**Source practice:** The play assigns mandatory gates to managed administration. Its standalone shell example matches deployment text and checks an approval variable; the enterprise discussion adds stronger policy and isolation layers.

**SASDLC interpretation:** Potential tension exists only if that illustrative string/variable gate is treated as sufficient operation-bound authorization. Task-controlled flags/environment, aliases, MCP and later consumers can select a different effect. See the bounded comparison below.

**Controls and joins:** [SASDLC-CONFIG-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-config-001), [SASDLC-AUTH-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-auth-001), [SASDLC-ACCEPT-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-accept-001), [SASDLC-EXEC-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-exec-001), [SASDLC-SECRET-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-secret-001), [SASDLC-EGRESS-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-egress-001). D4 platform owner protects loaded gate code/settings; D2/resource receivers enforce actual grants; D7 accepts exact effects; protected loader and final receiver origins witness coverage and denial.

**Check at use (SASDLC):** At actual effect admission, require resolved artifact/operation/recipient binding and negative tests across shell, helpers, MCP and delayed consumers; missing required coverage holds that path.

**Limits / implementation evidence:** The lesson itself says to customize its example. Managed custody helps but cannot alone establish every route or recipient. No operational configuration is supplied here.

<a id="ant-delivery-01"></a>
## ANT-DELIVERY-01 — CI/CD integration and deployment

**Deploy; relationship: partial overlap.** Conventional activity: [TRAD-DEPLOY-01](SDLC-TO-SASDLC.md#trad-deploy-01). [Source and locator](SOURCES.md#ant-delivery); [official lesson](https://academy.claude.com/courses/ai-native-sdlc-playbook/ci-cd-integration-and-deployment).

**Source practice:** The lesson proposes sandboxed pipeline jobs with scoped credentials, environment-specific deployment gates, an agent identity, human production authorization and rehearsed rollback.

**SASDLC interpretation:** These are relevant implementation patterns. Join accepted source to actual release bytes and receiving environment; provider exposure and secret custody remain separate facts. MCP tool admission does not grant release authority.

**Controls and joins:** [SASDLC-IDENTITY-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-identity-001), [SASDLC-SECRET-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-secret-001), [SASDLC-EXEC-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-exec-001), [SASDLC-AUTH-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-auth-001), [SASDLC-ACCEPT-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-accept-001), [SASDLC-BUILD-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-build-001), [SASDLC-EGRESS-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-egress-001). D2/D4/D5/D6 owners set identities, limits, recipients and lineage; actual CI/loader/release receivers enforce; independent build/receiver origins witness; D7 release authority accepts.

**Check at use (SASDLC):** Before release, require actual source/input/output/transfer identity and receiving target checks, with current credential and provider policy evidence; revalidate material change.

**Limits / implementation evidence:** A named cloud/provider agreement does not establish the particular data purpose, copies or ultimate recipient. Rollback is a consequential effect requiring its own current binding.

<a id="ant-metrics-01"></a>
## ANT-METRICS-01 — Closing the loop on metrics

**Maintain; relationship: partial overlap.** Conventional activity: [TRAD-MAINTAIN-01](SDLC-TO-SASDLC.md#trad-maintain-01). [Source and locator](SOURCES.md#ant-metrics); [official lesson](https://academy.claude.com/courses/ai-native-sdlc-playbook/closing-the-loop-on-metrics).

**Source practice:** Deterministic monitoring triggers diagnosis or gated response and returns findings to intent and human triage. The example includes PRs and previously approved runbooks, with recorded decisions and regression learning.

**SASDLC interpretation:** Classify actual runbook and queued effects, budgets, retries and cessation. Tie a credible incident to affected loaded material and invalidate stale joined evidence. Response bands are neither A-levels nor L-levels.

**Controls and joins:** [SASDLC-AUTH-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-auth-001), [SASDLC-DELEG-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-deleg-001), [SASDLC-REVOKE-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-revoke-001), [SASDLC-VULN-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-vuln-001), [SASDLC-EVID-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-evid-001), [SASDLC-ASSURE-001](../../controls/CONTROL-CATALOG.md#control-sasdlc-assure-001). D8 response owner coordinates substantive owners; D2 receivers/D4 queues enforce bounds; metric and effect origins witness; D7 accepts the bounded response class or a new material action.

**Check at use (SASDLC):** Before a response effect, check current grant and accepted runbook class, actual target and budget; observe cessation and reconcile unknown outcomes after cancellation.

**Limits / implementation evidence:** A standing automated rollback route remains reachable A3. Missing receipts do not prove rollback or justify blind retry. Full retained-copy disposal is not established in this inspected play.

## Gate examples need an assessed effect boundary

For ANT-HOOKS-01, compare the lesson's **What it looks like** and **Managed settings for a regulated enterprise** sections with SASDLC-AUTH-001's actual-route binding and SASDLC-ACCEPT-001's through-use acceptance, linked in that row. The apparent conflict arises only when assuming the example variable is authentic release approval and the matched shell command is the sole route. Under those assumptions the example cannot establish the stronger SASDLC property. A protected issuer, resolved effect checks and complete receiver coverage could support it. This is an implementation sufficiency question, not a demonstrated product exploit or a proposed normative change.

The inspected [settings documentation](SOURCES.md#claude-settings) distinguishes managed administration, local/project configuration, precedence and cloud delivery. Its rolling edition cannot validate an installed build. The lesson's example floor `2.1.193` is not proof that every displayed key has the required behavior in that version. Per-key reference retrieval was unavailable; this guide therefore adopts no key-by-key compatibility claim or operational snippet. Verify the actual runtime version, loaded settings, alternate paths and negative tests in a deployment assessment.

## What this comparison does not establish

- Full retention, disposal and live-context expiry are **not addressed in the inspected practice scope** sufficiently to map RETAIN as an implemented property. The reverse index preserves that absence; provider or product guidance may address it elsewhere.
- A skill/context file can improve work without becoming a security boundary. Admitted identity, protected configuration and independent criteria have distinct owners.
- Hooks, model diversity, separate worktrees, reviewer counts and approval clicks do not establish predicate-specific independence. Inspect [common roots](../../composition/COMMON-CAUSE-FAILURES.md), including shared model, context, repository, CI administration and approver.
- Deployment and response automation require actual recipient, artifact, operation, authority, budget and recovery bindings. An external practice without an exact match does not justify a new control.

Follow [the shared walkthrough](WORKED-WALKTHROUGH.md) to see these distinctions in one explicitly synthetic workflow.
