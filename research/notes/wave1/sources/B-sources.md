# Wave 1 B — Source register fragment

Workstream for every entry: **B — Frontier Lab & Platform Practices**. Access date for every entry: **2026-09-26**. Research cutoff: **2026-09-26**. All substantive entries are **primary sources**, opened through the web tool. “Verified” means the cited text was retrieved, not that its implementation was independently audited. For rolling docs, the access date identifies the observation; no immutable release snapshot was captured. Publication dates are not inferred from crawler dates.

## B-S01

- **Organization/author:** Anthropic / Louis Claxton.
- **Title/URL:** [The AI-Native SDLC playbook](https://claude.com/blog/the-ai-native-sdlc-playbook).
- **Date/version:** Published 2026-08-21; mutable HTML, no formal edition; worked configuration specifies minimum Claude Code 2.1.193.
- **Source type:** Workflow/adoption guide with technical examples; primary.
- **Relevance:** Lifecycle mapping, change records, governance, illustrative approval implementation.
- **Verification/locators:** Initial selective inspection was completed by a bounded follow-up on 2026-09-26 UTC: all available article text, code examples, tables, and captions through “Resources and acknowledgments” were read. Newly completed locators include “Legacy systems and the source of truth,” “Hooks as build-time guardrails,” “Continuous evals in CI,” “CI/CD integration and deployment,” the complete “Recurring codebase scans,” “Claude on call with Claude Tag,” and “Closing thoughts.” The report's coverage section records the intervening passages completed. Image pixels and linked references were not all inspected. No separately verified PDF found. Direct HTTP retrieval returned 403; official HTML remained accessible through web retrieval.
- **Follow-up effect:** Source-of-truth flexibility and retention of conventional scanning were acknowledged explicitly; no change to candidate controls or structural conclusions. Cutoff/access date remains 2026-09-26 UTC (follow-up began 21:11 UTC).

## B-S02

- **Organization:** Anthropic engineering.
- **Title/URL:** [Beyond permission prompts: making Claude Code more secure and autonomous](https://www.anthropic.com/engineering/claude-code-sandboxing).
- **Date/version:** 2025-10-20; describes then-new beta/research-preview runtime.
- **Source type:** First-party engineering announcement; primary.
- **Relevance:** OS filesystem/network isolation and permission fatigue.
- **Verification/locators:** Opened “Sandboxing: a safer and more autonomous approach” and “Sandboxed bash tool.” Seatbelt/bubblewrap, proxy outside sandbox, subprocess coverage. Launch language is not a guarantee for every later release or configuration; compare B-S04.

## B-S03

- **Organization:** Anthropic engineering.
- **Title/URL:** [How we contain Claude across products](https://www.anthropic.com/engineering/how-we-contain-claude).
- **Date/version:** 2026-05-25; first-party architecture/retrospective, no fixed implementation version.
- **Source type:** Engineering and incident account; primary.
- **Relevance:** Model/environment distinction, multi-surface containment, recipient-aware egress.
- **Verification/locators:** “Three types of risk,” “Patterns for containing agents,” “Risk we missed: Exfiltration through an approved domain.” Documents attacker-account upload through allowed Anthropic API and proxy repair. Attribution preserved; incident was not independently reproduced. Also describes local MCP servers outside Cowork VM.

## B-S04

- **Organization:** Anthropic / Claude Code Docs.
- **Title/URL:** [Configure the sandboxed Bash tool](https://code.claude.com/docs/en/sandboxing).
- **Date/version:** Rolling documentation; publication/update date not displayed in retrieved text. Version references include 2.1.199 credential masking, 2.1.246 settings-source behavior, 2.1.257 diagnostics.
- **Source type:** Technical product documentation; primary.
- **Relevance:** Policy scope, secret custody, escape paths, network limitation evidence.
- **Verification/locators:** “Protect credentials,” “Mask credentials,” “Keep developers from widening the policy,” “Limitations / Security limitations.” Read explicit TLS/domain, Unix-socket, filesystem, and excluded-command caveats. Product behavior not tested; do not infer a complete boundary from the title.

## B-S05

- **Organization:** Anthropic / Claude Code Docs.
- **Title/URL:** [Settings files and precedence](https://code.claude.com/docs/en/settings).
- **Date/version:** Rolling; update date unavailable. Explicit pre-2.1.257 behavior distinction for permission mode.
- **Source type:** Configuration reference; primary.
- **Relevance:** Administrator policy, precedence, unsupported or ignored settings.
- **Verification/locators:** “Organization settings override everything,” “A flag or environment variable sets the same thing,” “A value you set is ignored.” Key-specific exceptions matter; this is not a universal claim that all arrays or flags are immutable.

## B-S06

- **Organization/author:** Anthropic / Jason Clinton.
- **Title/URL:** [How Anthropic secures its AI-native software development lifecycle](https://claude.com/blog/how-anthropic-secures-its-ai-native-software-development-lifecycle).
- **Date/version:** 2026-07-21; organizational engineering account, no independently audited maturity claim.
- **Source type:** First-party security practice article; primary.
- **Relevance:** Secure-development baseline, risk-tiered review, human accountability, invariants.
- **Verification/locators:** Introduction, “Code,” “Review (CI),” “Deploy (CD),” “Monitor.” Opened descriptions of conventional scanning, scoped review agents, human sampling, and invariant tests. Productivity and vulnerability-count claims are not relied upon.

## B-S07

- **Organization:** OpenAI / ChatGPT Learn.
- **Title/URL:** [Agent approvals & security](https://learn.chatgpt.com/docs/agent-approvals-security).
- **Date/version:** Rolling documentation; no publication/update date shown. Accessed canonical redirect from `/codex/agent-approvals-security`.
- **Source type:** Technical product documentation; primary.
- **Relevance:** Sandbox versus approvals, network path coverage, deployment differences.
- **Verification/locators:** “Sandbox and approvals,” “DNS rebinding protections,” “Traffic outside the command network proxy.” Explicitly lists surfaces outside command proxy and describes DNS checks as best effort. Former `/codex/security` now resolves to security-scanning product; it is not substituted for this page.

## B-S08

- **Organization:** OpenAI / ChatGPT Learn.
- **Title/URL:** [Sandbox](https://learn.chatgpt.com/docs/sandboxing).
- **Date/version:** Rolling; update date unavailable; platform-specific backend documentation.
- **Source type:** Technical overview; primary.
- **Relevance:** Child-process coverage and distinction between technical restriction and approvals.
- **Verification/locators:** “What the sandbox does,” “Prerequisites.” Read command inheritance and Seatbelt/Windows/Linux implementation discussion. Does not establish coverage of all connector or browser calls.

## B-S09

- **Organization:** OpenAI / ChatGPT Learn.
- **Title/URL:** [Agent internet access](https://learn.chatgpt.com/docs/cloud/internet-access).
- **Date/version:** Rolling; update date unavailable; redirected from `developers.openai.com/codex/cloud/agent-internet`.
- **Source type:** Cloud configuration documentation; primary.
- **Relevance:** Setup/execution phase boundary, destination and method restriction.
- **Verification/locators:** Opening default/setup statement; “Risks of agent internet access,” “Domain allowlist,” “Allowed HTTP methods.” Method filters are documented protection, not a claim of complete information-flow confinement.

## B-S10

- **Organization:** OpenAI / ChatGPT Learn.
- **Title/URL:** [Managed configuration](https://learn.chatgpt.com/docs/enterprise/managed-configuration).
- **Date/version:** Rolling; update date unavailable. Permission-profile allowlists require Codex 0.138.0+; 0.137.0 and earlier ignore specified fields. Network requirements marked experimental.
- **Source type:** Enterprise technical configuration; primary.
- **Relevance:** Mandatory requirements versus defaults, version-aware enforcement, policy load failure.
- **Verification/locators:** Opening definitions, cloud cache/load discussion, “Confirm the admin and employee experience,” “Control available permission profiles,” “Configure network access requirements.” Version/OS support and separate traffic paths qualify guarantees. No tenant-level test performed.

## B-S11

- **Organization:** OpenAI.
- **Title/URL:** [Sandbox security — Agents API](https://developers.openai.com/api/docs/guides/agents-api/environments/security).
- **Date/version:** Rolling API guide; update date and fixed API release unavailable in retrieved text.
- **Source type:** Architecture/security guidance; primary.
- **Relevance:** Isolated workloads, restricted executor keys, secret brokering, MCP connection location.
- **Verification/locators:** “Separate credentials,” “Broker third-party access,” “Restrict network access.” Read explicit warning that agent-generated code can read environment keys and injected real secrets. Scope of executor keys differs from application keys.

## B-S12

- **Organization:** GitHub.
- **Title/URL:** [Risks and mitigations for GitHub Copilot cloud agent](https://docs.github.com/en/copilot/concepts/security-governance-and-network-settings/risks-and-mitigations).
- **Date/version:** Rolling cloud-agent documentation; update date unavailable.
- **Source type:** Product security architecture/limitations; primary.
- **Relevance:** Branch and identity restriction, review authority, pipeline triggers.
- **Verification/locators:** “Copilot cloud agent can push code changes to your repository.” Documents configurable automatic workflow execution and additional approval details. Distinguish current cloud-agent wording from historical “coding agent” references and local products.

## B-S13

- **Organization:** GitHub.
- **Title/URL:** [Customizing or disabling the firewall for GitHub Copilot](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-the-firewall).
- **Date/version:** Rolling; update date unavailable; cloud agent/code review settings described.
- **Source type:** Configuration and limitation documentation; primary.
- **Relevance:** Egress scope, MCP/setup exclusions, explicit bypass caveat.
- **Verification/locators:** “Overview,” “Limitations,” “Understanding the recommended firewall allowlist.” Full limitations text opened. Do not present this as comprehensive containment or a guarantee against sophisticated attacks.

## B-S14

- **Organization:** Google / Gemini CLI.
- **Title/URL:** [Sandboxing in Gemini CLI](https://geminicli.com/docs/cli/sandbox/).
- **Date/version:** Page states last updated 2026-07-17; rolling, not pinned to a CLI release.
- **Source type:** Official technical documentation; primary.
- **Relevance:** Backend-dependent strength, broad reads/network, expansion approval.
- **Verification/locators:** “Sandboxing methods / macOS Seatbelt,” “Tool sandboxing,” “Sandbox expansion,” “Security notes.” Read default `permissive-open` profile and run-specific expansion. Strongest-backend marketing was not treated as a measured comparative result.

## B-S15

- **Organization:** Google / Gemini CLI.
- **Title/URL:** [Policy engine](https://geminicli.com/docs/reference/policy-engine/).
- **Date/version:** Last updated 2026-04-30; rolling; no release pin.
- **Source type:** Official policy reference; primary.
- **Relevance:** External tool decision engine, admin precedence, policy loading, delegation.
- **Verification/locators:** “Priority system and tiers,” “System-wide policies,” “Security Requirements,” “Default policies.” Page warns workspace tier is nonfunctional and insecure system directories are ignored. Numerical tier table/examples conflict; report avoids asserting those numbers as reliable semantics.

## B-S16

- **Organization:** Microsoft.
- **Title/URL:** [Agent Safety](https://learn.microsoft.com/en-us/agent-framework/concepts/agents/safety).
- **Date/version:** Last updated 2026-08-25; rolling Agent Framework docs.
- **Source type:** Developer security guidance; primary.
- **Relevance:** Tool argument distrust, approval defaults, application responsibility.
- **Verification/locators:** “Understand trust boundaries,” “Validate function inputs,” “Require approval for high-risk tools.” Page includes a generic authorization banner, but substantive body was available and read; no gated material was inferred.

## B-S17

- **Organization:** Microsoft Azure.
- **Title/URL:** [AI agent shared responsibility model](https://learn.microsoft.com/en-us/azure/security/fundamentals/shared-responsibility-ai-agent).
- **Date/version:** Last updated 2026-08-26; illustrative governance guidance, not a contractual allocation.
- **Source type:** Architecture/governance guidance; primary.
- **Relevance:** Operator/provider obligations, tools/actions, state, delegation.
- **Verification/locators:** “Division of responsibility,” “Agent orchestration layer,” “AI agent layer overview.” Guidance distinguishes SaaS/PaaS/IaaS duties; no inference that platform purchase discharges customer authorization responsibilities.

## B-S18

- **Organization:** Microsoft.
- **Title/URL:** [Agent Security with FIDES](https://learn.microsoft.com/en-us/agent-framework/agents/security).
- **Date/version:** Last updated 2026-09-16; experimental Python-only `agent-framework-core` feature.
- **Source type:** Implementation/security design documentation; primary.
- **Relevance:** Integrity/confidentiality propagation, tool mediation, label trust.
- **Verification/locators:** “The threat model,” “When to use FIDES,” “Current limitations.” Default unlabeled confidentiality is PUBLIC; MCP authority can be enabled explicitly. The linked paper and implementation were not audited, so claims of determinism are bounded to the documented design.

## B-S19

- **Organization:** Amazon Web Services.
- **Title/URL:** [Policy in Amazon Bedrock AgentCore: Control Agent Interactions](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/policy.html).
- **Date/version:** Rolling `latest` developer guide; update date/version unavailable.
- **Source type:** Service architecture documentation; primary.
- **Relevance:** Gateway enforcement outside agent code, policy authoring versus evaluation.
- **Verification/locators:** Opening architecture, “Key benefits / Deterministic enforcement,” “Key features.” Wording limits interception to gateway traffic. Natural-language-generated policy and probabilistic information-provider signals must not be confused with a universally deterministic security outcome.

## B-S20

- **Organization:** Amazon Web Services.
- **Title/URL:** [AgentCore Gateway and Policy in AgentCore IAM Permissions](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/policy-permissions.html).
- **Date/version:** Rolling `latest` guide; update date/version unavailable.
- **Source type:** IAM implementation reference; primary.
- **Relevance:** Runtime versus resource-management authority; policy-service dependencies.
- **Verification/locators:** “Overview,” “Gateway Execution Role,” “Trust Policy,” “Permission Policy.” Read separation of two roles and behavior when authorization permissions are missing. Example permissions need deployment-specific narrowing; sample JSON is not a universal baseline.

## B-S21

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
