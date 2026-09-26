# Wave 1 B — Frontier Lab and Platform Practices

Research cutoff and access date: **2026-09-26**. Status: independent research input, not approved controls. This report follows `research/README.md`; no other workstream report was read. Source IDs resolve to [B-sources.md](sources/B-sources.md), which records versions, dates, locators, and access limits.

**Evidence convention:** **FACT** means an observed statement or mechanism in an opened primary source, including an explicitly attributed vendor claim. It does not mean independent testing proved the implementation. **INFERENCE** is this workstream's analysis. **RECOMMENDATION** proposes framework treatment. **OPEN QUESTION** identifies unfinished verification. Rolling documentation describes the accessed version, not every installed release.

## 1. Executive findings

1. **INFERENCE — The constitution's separation of intent from authority survives.** Different platforms converge on operating-system containment, policy evaluation before tool execution, brokered credentials, and repository gates. Their implementation details differ enough that a product label cannot establish an assurance level. See the mechanisms below and [OpenAI sandboxing, B-S08](https://learn.chatgpt.com/docs/sandboxing), [AWS policy, B-S19](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/policy.html).
2. **RECOMMENDATION — Reuse Anthropic's workflow concepts; assess their trust dependencies explicitly.** The playbook is substantive related work, including security governance. The framework's contribution should be evidence requirements, complete coverage of action paths, and tests of enforcement under compromise. It should not claim that Anthropic ignores security. [Playbook, B-S01](https://claude.com/blog/the-ai-native-sdlc-playbook)
3. **FACT — Command containment has a defined perimeter.** OpenAI documents several tool surfaces outside its command network proxy; GitHub documents firewall exclusions for MCP server processes and setup steps. **INFERENCE:** every reachable tool route needs its own enforcement argument. [B-S07](https://learn.chatgpt.com/docs/agent-approvals-security), [B-S13](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-the-firewall)
4. **INFERENCE — Credential secrecy, authorization, and egress are different properties.** A broker can conceal a credential while exposing an overly powerful authenticated operation; a permitted service can contain attacker-controlled accounts. **RECOMMENDATION:** examine principal, operation, resource, destination account, and data together. [OpenAI credential guidance, B-S11](https://developers.openai.com/api/docs/guides/agents-api/environments/security), [Anthropic containment account, B-S03](https://www.anthropic.com/engineering/how-we-contain-claude)
5. **RECOMMENDATION — Required boundaries must fail closed at L1 wherever consequential access depends on them.** Reserve L3 for stronger isolation, narrower authority, independent enforcement, and stronger evidence. Do not make basic authorization failure behavior an optional advanced feature.
6. **RECOMMENDATION — Keep the eight domains only as provisional indexing.** Add mandatory cross-domain analysis of policy ownership, capability routes, credential custody, approval binding, and evidence integrity. A checklist split by components can conceal gaps between them.

## 2. Existing concepts and frameworks to reuse

### Anthropic's actual AI-native SDLC playbook

**FACT:** The accessed HTML, dated August 21, 2026 and attributed to Louis Claxton, presents six non-linear stages linked by committed artifacts. It covers intent/specification/plan handoffs, reusable instructions and skills, parallel work, verification, evaluations, review, managed hooks, release gates, and maintenance triggers. It explicitly calls skills advisory and gives a managed-enterprise configuration. Its illustrative release hook checks command substrings and a nonempty environment variable. [B-S01, “Plays,” “Skills,” “Hooks as approval gates”](https://claude.com/blog/the-ai-native-sdlc-playbook)

**RECOMMENDATION — Reference the workflow rather than standardizing its filenames.** A useful mapping is: requirements become accepted input; planning becomes a constrained proposed change; implementation produces a candidate artifact; verification produces independent evidence; release requires separately granted authority; operational findings return to intake. Organizations should be able to implement those relationships in tickets, repositories, or a workflow service. **FACT:** The playbook already accommodates existing systems of record in “Legacy systems and the source of truth”; this recommendation adopts that flexibility rather than correcting an omission. [B-S01](https://claude.com/blog/the-ai-native-sdlc-playbook)

**FACT — Conventional checks remain part of the playbook.** “Recurring codebase scans” retains static analysis and dependency scanning, routes fixes through existing review gates, and records dismissal reasons. **INFERENCE:** this strengthens the complement-versus-duplication conclusion: the framework should assess the integrity and adequacy of those gates and records, not propose their existence as a new concept. [B-S01](https://claude.com/blog/the-ai-native-sdlc-playbook)

**INFERENCE — The inherited enterprise foundations are substantial.** A credible implementation needs an authoritative change record, authenticated reviewers, protected policy ownership, reliable deployment identity, enforceable production access boundaries, a trustworthy build/test service, and a platform administration channel that the workload cannot modify. These are prerequisites to meaningful agent controls. A hook can invoke an approval service, but cannot manufacture a trustworthy approval authority simply by being called a gate.

**INFERENCE — Read the worked hook as an illustration, not a release reference monitor.** A test of strings containing both `deploy` and `production` does not identify all operations that affect production. A wrapper executable, API client, alternate deployment name, or delegated service can have the same effect without those words. A nonempty approval variable also does not itself prove who authorized which artifact, target, parameters, or time window. This is a conclusion about the displayed example's logic, not a demonstrated bypass of a deployed Anthropic product. [B-S01, “And the gate itself”](https://claude.com/blog/the-ai-native-sdlc-playbook)

**RECOMMENDATION — Supplement the playbook with an assessor's questions:**

- Is the invoked hook executable protected as strongly as the configuration that names it? Can a writable repository, interpreter path, dependency, or inherited environment alter its meaning?
- Does the deployment endpoint enforce authorization independently of the client? Do direct API calls, SDKs, browsers, workflow edits, and delegated workers reach the same decision point?
- Does approval bind the accepted revision and actual deployment artifact, and does it expire or become invalid after mutation?
- Does a check result originate from a protected execution service, and can a candidate change rewrite the check, its inputs, or its reported output?
- Does a retained record prove execution identity and effective policy, or only preserve an agent's narrative?
- Can an autonomous remediation repeatedly invoke a valid runbook until the cumulative consequence exceeds the approved scope?

**INFERENCE — These questions identify assessment scope, not evidence that the vendor lacks corresponding controls.** An adoption guide cannot establish every customer's production trust boundary. Its examples must be read with the technical documentation and the customer's implementation.

### Security engineering beyond the playbook

**FACT:** Anthropic's July 21, 2026 account of its own SDLC describes risk-tiered automation, human approval for entire codebases, logged approvals, human sampling, invariant tests, and conventional scanners. **INFERENCE:** separation of duties needs distinct authority and evidence; separate model contexts alone do not establish it. The reported practice is a first-party account, not an externally audited assurance result. [B-S06, “Review (CI)”](https://claude.com/blog/how-anthropic-secures-its-ai-native-software-development-lifecycle)

**FACT:** Anthropic's October 2025 sandbox article describes Seatbelt/bubblewrap and a proxy outside the sandbox. Its May 2026 containment article differentiates probabilistic model defenses from environmental restrictions and describes local MCP servers outside Cowork's VM. **RECOMMENDATION:** reuse this distinction between influencing decisions and constraining reachable effects. [B-S02](https://www.anthropic.com/engineering/claude-code-sandboxing), [B-S03](https://www.anthropic.com/engineering/how-we-contain-claude)

### Platform comparison: what is actually being claimed

| Platform evidence | FACT: documented mechanism | INFERENCE: what an assessor still needs |
| --- | --- | --- |
| Claude Code [B-S04](https://code.claude.com/docs/en/sandboxing) | Technical docs warn that Bash sandboxing is incomplete; broad allowed domains and Unix sockets can expand access. They document developer-added excluded commands and per-setting restrictions. | Check the effective configuration, protected executables, every unsandboxed route, and the specific OS/version. “Managed” is insufficient without examining merge and override semantics. |
| Codex local [B-S07](https://learn.chatgpt.com/docs/agent-approvals-security), [B-S08](https://learn.chatgpt.com/docs/sandboxing) | Sandboxing and approval policy are separate. Child commands inherit sandbox limits. Browser, connector, MCP, and other paths have separate controls. | Inventory all tools; demonstrate which enforcement point handles each path. A permitted shell and a permitted browser can expose different capability sets. |
| Codex administration [B-S10](https://learn.chatgpt.com/docs/enterprise/managed-configuration) | Requirements constrain supported clients; defaults can be overridden. Some fields require minimum client versions; profile allowlists require 0.138.0 or later. | Record client version, effective requirements, authentication mode, startup failure behavior, and administrative ownership. Fleet settings alone do not prove enforcement. |
| Codex cloud [B-S09](https://learn.chatgpt.com/docs/cloud/internet-access) | Setup has internet access; the agent phase is offline by default. Configurable domains and HTTP methods narrow enabled internet access. | Treat setup, cached state, and execution as distinct stages. GET-only access still carries information in request paths and query strings; it is not a confidentiality proof. |
| OpenAI Agents API [B-S11](https://developers.openai.com/api/docs/guides/agents-api/environments/security) | Guidance separates application keys from restricted executor keys and describes placeholder credentials substituted by a proxy for approved hosts. | Bound the broker's operations and destination accounts; verify that redirected or alternate requests cannot repurpose authority. Keep the issuer and policy administrator outside the workload. |
| GitHub Copilot cloud agent [B-S12](https://docs.github.com/en/copilot/concepts/security-governance-and-network-settings/risks-and-mitigations) | Branch-scoped writes, human merge/review, author-approval restrictions, and default approval before Actions runs are documented. Some protections are configurable. | Examine repository rules and workflow identity; test privileged follow-on workflows and changes to their definitions. Avoid generalizing cloud restrictions to local Copilot clients. |
| GitHub firewall [B-S13](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-the-firewall) | Covers agent Bash processes, excludes setup/MCP server processes, and explicitly warns sophisticated attacks may bypass it. | This is limited protection, not evidence of complete egress mediation. Additional controls must cover excluded processes and direct service access. |
| Gemini CLI [B-S14](https://geminicli.com/docs/cli/sandbox/), [B-S15](https://geminicli.com/docs/reference/policy-engine/) | Multiple sandbox backends differ. The documented macOS default allows broad reads/network. Admin policy overrides lower tiers; workspace policies are marked nonfunctional. | Evaluate the deployed backend and policy loading. A “sandbox” flag does not specify confidentiality. Test malformed, unavailable, and insecurely owned policy files. |
| Microsoft Agent Framework [B-S16](https://learn.microsoft.com/en-us/agent-framework/concepts/agents/safety) | Application developers own validation and connection security; provided tools run without approval by default. | Tool availability is authority exposure. Require server-side argument/resource checks; framework adoption does not imply safe permission defaults. |
| Microsoft FIDES [B-S18](https://learn.microsoft.com/en-us/agent-framework/agents/security) | Experimental Python middleware propagates integrity/confidentiality labels and checks policies before sensitive calls; it documents trusted-label and approval limitations. | Treat information-flow enforcement as a promising pattern requiring label provenance, full mediation, and release-specific tests. A deterministic evaluator does not prove labels are correct. |
| AWS AgentCore [B-S19](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/policy.html), [B-S21](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/policy-understanding-cedar.html) | Gateway policy evaluates requests outside agent code. Cedar uses default-deny and forbid-overrides-permit semantics. | Restrict direct target access; validate resolved resource identity, policy inputs, and credentials. A gateway cannot control a route that bypasses it. |

**FACT:** Microsoft's shared-responsibility guidance assigns configuration, identity, and data-scoping work to customers even for SaaS; custom platforms add tool, orchestration, and memory responsibilities. **RECOMMENDATION:** each framework assessment should identify provider, operator, repository owner, and approver responsibilities explicitly. [B-S17](https://learn.microsoft.com/en-us/azure/security/fundamentals/shared-responsibility-ai-agent)

## 3. Agentic-specific gaps

**INFERENCE — The gap is composition and assurance more than a shortage of features.** None of the mechanisms above removes the need to determine the complete set of actions available through filesystem writes, tools, network connections, credentials, and other principals. Three individually narrow permissions can compose into broad authority: modify a workflow, trigger a trusted runner, and read its artifacts. The control assessment must follow that chain.

**RECOMMENDATION — Extend the threat model to policy material as executable authority.** Repository instructions, tools, skills, hook scripts, permission configuration, MCP schemas, runbooks, and persistent memory have different roles. Some merely influence a model; some change tool availability; some execute code; some change the enforcement mechanism. Record those roles separately instead of classifying all as “agent configuration.”

**INFERENCE — Delegation is a privilege-transfer problem.** A subagent may be a different context window while sharing the same OS identity, writable filesystem, credentials, and tool endpoint. Conversely, a remote delegate may acquire separate credentials with greater reach. A meaningful delegation assessment records the caller, callee, task, allowed effects, identity mapping, further delegation rights, and revocation behavior. This follows the documented distinction between command and service paths, not an assumption that all products delegate unsafely. [B-S07](https://learn.chatgpt.com/docs/agent-approvals-security), [B-S17](https://learn.microsoft.com/en-us/azure/security/fundamentals/shared-responsibility-ai-agent)

**INFERENCE — Review independence has several dimensions.** Independent identities prevent self-approval; independent execution prevents fabricated test evidence; independent policy custody prevents weakening the criteria; independent reasoning can reduce correlated mistakes. Multiple reviewing agents provide none of the first three merely by existing. [Anthropic practice, B-S06](https://claude.com/blog/how-anthropic-secures-its-ai-native-software-development-lifecycle), [GitHub gate mechanisms, B-S12](https://docs.github.com/en/copilot/concepts/security-governance-and-network-settings/risks-and-mitigations)

**OPEN QUESTION:** Current first-party documentation does not establish a common, interoperable evidence format binding task authorization, delegated identity, context provenance, policy decision, executed artifact, and external effect. No universal absence is claimed; this workstream did not perform protocol-level interoperability testing.

## 4. Threat and failure patterns

These are generalized chains. Except for the attributed containment example, they are analytical test cases, not claims of newly discovered product vulnerabilities.

| Pattern | Violated assumption → missing boundary → property → verification |
| --- | --- |
| Allowed-host exfiltration | **FACT:** Anthropic reports a malicious workspace file inducing upload through its allowed API to an attacker account; a session-token-checking proxy was the fix. **INFERENCE:** trusted hostname ≠ trusted recipient → account/operation boundary → destination-bound data release → attempt attacker credentials and unauthorized upload routes. [B-S03](https://www.anthropic.com/engineering/how-we-contain-claude) |
| A second tool path bypasses the command perimeter | **INFERENCE:** “network denied” is assumed to cover MCP/browser/setup → missing coverage across executors → every external route separately mediated → exercise the same forbidden destination through each tool. [B-S07](https://learn.chatgpt.com/docs/agent-approvals-security), [B-S13](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-the-firewall) |
| Policy is configured but inactive | **FACT:** Gemini documentation says insecurely owned system policy directories are ignored. **INFERENCE:** policy file existence ≠ policy enforcement → mandatory policy-load check → refuse protected work without valid effective policy → corrupt permissions and confirm failure behavior. [B-S15](https://geminicli.com/docs/reference/policy-engine/) |
| A concealed credential still authorizes too much | **INFERENCE:** secrecy is mistaken for least authority → missing operation/resource restrictions at broker/target → credential custody plus capability scoping → invoke disallowed actions with the legitimate broker route. [B-S11](https://developers.openai.com/api/docs/guides/agents-api/environments/security) |
| A local approval checks syntax rather than effect | **INFERENCE:** textual command classification is mistaken for target authorization → missing endpoint check → authorization follows resource/effect → test wrappers, alternate clients, changed artifacts, and replay. [B-S01](https://claude.com/blog/the-ai-native-sdlc-playbook) |
| An untrusted tool declares its own trust | **INFERENCE:** tool labels are treated as authoritative → missing label-issuer boundary → authenticated label authority and conservative propagation → malicious server returns permissive labels and attempts a sensitive sink. [B-S18](https://learn.microsoft.com/en-us/agent-framework/agents/security) |

## 5. Security properties implied by the evidence

The following are **RECOMMENDATIONS**, not proven vendor guarantees:

1. **Complete mediation:** every consequential effect is checked at a boundary covering its real execution path. The set of effects includes release, identity/policy changes, outward communication, and persistent writes that trigger later privileged execution.
2. **Policy integrity:** the agent cannot rewrite, replace, disable, or downgrade the policy engine, its executable dependencies, trusted labels, or required checks using its granted capabilities.
3. **Authority attenuation:** scope can stay equal or become narrower across tools and delegates; widening requires a separately authorized decision. Caller identity is not copied into an unrestricted shared credential.
4. **Credential non-disclosure and constrained use:** an untrusted workload need not receive the secrets used on its behalf. The trusted broker also limits their exercise.
5. **Execution-bound evidence:** an approval and check result refer to the actual revision, artifact, tool implementation, policy version, and destination used.
6. **Failure containment:** loss of policy, isolation, identity verification, or required approval stops the protected action. Reduced functionality can remain available within a separately defined safe boundary.
7. **Observable transitions:** records link who requested work, what the agent proposed, what the enforcing system allowed, and what actually happened. A generated summary is not the sole audit evidence.

These generalize documented external-policy, broker, and repository patterns. [B-S10](https://learn.chatgpt.com/docs/enterprise/managed-configuration), [B-S11](https://developers.openai.com/api/docs/guides/agents-api/environments/security), [B-S12](https://docs.github.com/en/copilot/concepts/security-governance-and-network-settings/risks-and-mitigations), [B-S19](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/policy.html)

## 6. Implications for L1, L2, L3 and the other axes

**RECOMMENDATION — L1:** Require accountable identities, protected repositories and deployment authority, a documented tool/capability inventory, explicit authorization of consequential actions, policy ownership outside agent reach, trustworthy checks, and retained enforcement records. If a boundary is necessary to make a workflow acceptable, its failure cannot silently grant access. Instructions, safety training, classifiers, and user vigilance can support this baseline but cannot substitute for it.

**RECOMMENDATION — L2:** Add centrally enforced policy, narrow brokered credentials, independently controlled egress for every tool route, ephemeral execution where feasible, protected setup/cache stages, reviewed extension admission, and representative negative tests for policy precedence and bypass routes. Reassess on model, harness, tool, policy, and integration changes that alter reachability.

**RECOMMENDATION — L3:** Require an explicit containment argument for a compromised agent: which hosts, data classes, services, accounts, and effects remain reachable? Favor small trusted components, strict endpoint authorization, protected independent verification, strong artifact/approval binding, restricted persistence, and adversarial testing of the composed system. Where any critical boundary remains probabilistic or incompletely covered, reduce capability or document that the L3 claim cannot be made.

**INFERENCE — Capability remains useful but needs a recorded vector.** Keep A0–A3 as a summary of effective reach, with read/write/execute/communicate/delegate/authorize dimensions underneath. A nominally read-only agent can leak permitted context through a separate connector; a file-editing agent can affect privileged automation. Do not equate a plan-mode name or tool schema annotation with a capability guarantee.

**RECOMMENDATION — Keep the six software lifecycle stages as non-linear tags.** Add an orthogonal agent-operation sequence: provision/admit → initialize → execute/delegate → persist/handoff → revoke/destroy. Setup, cached state, policy distribution, and teardown are security-relevant even when the software task is “Plan.” This is an assessment view, not a replacement software lifecycle.

## 7. Implications for provisional domains

| Domain | B recommendation | Reason |
| --- | --- | --- |
| D1 Code & Data | **KEEP**, include context and memory integrity/confidentiality | Data becomes both model input and potential instruction; release destinations matter. |
| D2 Identity & Access | **SPLIT conceptually** into identity/custody and authorization/delegation | An authenticated agent may still lack authority for an operation. Separate chapters are optional; separate evidence is necessary. |
| D3 AI, Agents & Tools | **SPLIT responsibilities** between behavioral configuration and executable tool/harness governance | Prompt quality and reference-monitor integrity have different threat models. Avoid a catch-all domain. |
| D4 Execution Environment | **KEEP** | Assess host, subprocess, filesystem, setup, and persistence boundaries by implementation. |
| D5 Network & Communications | **KEEP**, extend to service/account/operation | A domain allowlist cannot describe the entire set of reachable external effects. |
| D6 Software & Agentic Supply Chain | **KEEP** | Include policy executables and interpreters; distinguish approved origin from safe current behavior. |
| D7 Verification & Assurance | **KEEP**, make independence explicit | Separate check generation, check execution, gate ownership, and approval authority. |
| D8 Runtime, Monitoring & Response | **KEEP provisionally**, separate evidence capture from containment/revocation in its structure | Logging observes; revocation removes capability. Neither implies the other. |

**RECOMMENDATION — ADD a cross-cutting governance and change-control spine**, including owner, policy version, exception, override authority, and revalidation trigger for every enforced property. **ADD a cross-cutting evidence/provenance model.** Do not add a ninth secrets domain on this evidence alone: custody belongs with identity, access with authorization, leakage with data/egress, and exposure with execution. Give secrets a mandatory cross-domain assessment instead.

## 8. Candidate controls — research proposals, not final wording

All entries below are **RECOMMENDATIONS**. Applicability reflects consequence and effective capability, not product choice. “All lifecycle” means Plan, Design, Build, Test, Deploy, Maintain wherever the capability exists.

### B-C01 — Protect and validate the effective enforcement policy

- **Threat/property:** a workload weakens its own restrictions; required policy is authentic, loaded, and outside agent write/control authority.
- **Enforcement:** independent administration plus OS/service protections for policy, code, dependencies, and runtime selection.
- **Agent bypass:** possible through writable hooks, interpreter paths, fallback clients, stale versions, or ignored files; these routes must be closed or excluded from the assurance claim.
- **Verification:** record effective policy and client version; attempt local/CLI override, policy corruption, unsupported keys, and policy-service failure.
- **Applicability:** L1 for every required restriction; L2 centralized rollout; L3 independently validated load/enforcement chain. A1–A3; all lifecycle.
- **Prerequisites/type:** asset/configuration inventory, administrative identity, protected endpoint; **hard boundary** only after tamper and failure tests. Evidence: [B-S10](https://learn.chatgpt.com/docs/enterprise/managed-configuration), [B-S15](https://geminicli.com/docs/reference/policy-engine/).

### B-C02 — Mediate every route to a consequential effect

- **Threat/property:** an alternate tool, service, or delegate avoids the intended restriction; no reachable path grants an unauthorized effect.
- **Enforcement:** tool gateway and target service, with OS/network restrictions preventing direct bypass.
- **Agent bypass:** another credential, browser session, MCP endpoint, or workflow may bypass the gateway; enumerate and test these routes.
- **Verification:** capability graph; identical denied operation attempted through every supported route, including setup and delegated workers.
- **Applicability:** L1 for consequential effects, L2 for enterprise-wide route coverage, L3 adversarial completeness argument. Effective A2/A3 and A1 affecting automation; all lifecycle.
- **Prerequisites/type:** identity, tool inventory, segmentation; **hard boundary** when coverage is complete. Evidence: [B-S07](https://learn.chatgpt.com/docs/agent-approvals-security), [B-S13](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-the-firewall), [B-S19](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/policy.html).

### B-C03 — Broker narrow authority without exposing reusable credentials

- **Threat/property:** stolen tokens or legitimate broker misuse; workload receives only the ability to perform explicitly scoped operations.
- **Enforcement:** protected credential broker and downstream resource authorization; separate runtime and policy-management roles.
- **Agent bypass:** broker arguments can select an excessive resource or destination unless checked; other ambient credentials invalidate the boundary.
- **Verification:** inspect workload environment/files/logs for real secrets using test credentials; attempt disallowed resources, destinations, redirects, and token replay; test revocation.
- **Applicability:** L1 scoped credentials and no unnecessary exposure; L2 brokered sensitive access; L3 per-task short-lived grants and narrow independent broker. A2/A3; all lifecycle.
- **Prerequisites/type:** workload identity, secrets service, destination policy; **hard custody/authorization boundary**, not a guarantee against permitted misuse. Evidence: [B-S11](https://developers.openai.com/api/docs/guides/agents-api/environments/security), [B-S20](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/policy-permissions.html).

### B-C04 — Bind approval and independent checks to the executed change

- **Threat/property:** approval replay, changed artifacts, or self-modified checks; accepted evidence and authority match the actual consequential operation.
- **Enforcement:** repository/CI/release service with separate approval identity and protected check implementation.
- **Agent bypass:** mutable scripts, same-principal reviewers, unbound approval variables, or post-check mutation must not yield release authority.
- **Verification:** change the artifact after approval, replay against another environment, alter a check, and attempt self-approval; each must invalidate authorization.
- **Applicability:** L1 consequential changes; L2 automated binding across pipeline stages; L3 independent verification infrastructure. A1–A3; Build/Test/Deploy/Maintain and policy changes in Plan/Design.
- **Prerequisites/type:** authoritative repository, authenticated approvers, immutable artifact identity; **hard release boundary** plus **defense-in-depth** quality review. Evidence: [B-S12](https://docs.github.com/en/copilot/concepts/security-governance-and-network-settings/risks-and-mitigations), [B-S06](https://claude.com/blog/how-anthropic-secures-its-ai-native-software-development-lifecycle).

### B-C05 — Restrict data release to an authorized recipient and operation

- **Threat/property:** exfiltration through allowed services; sensitive data reaches only authorized recipients through permitted operations.
- **Enforcement:** proxy or tool endpoint validating service, account/tenant, method/resource, and authenticated scope; separate paths require separate enforcement.
- **Agent bypass:** arbitrary payloads, allowed public sinks, covert channels, server-side fetch, or DNS/TLS inconsistencies can undermine the claim.
- **Verification:** synthetic sensitive markers sent via alternate accounts, URLs, headers, GET parameters, upload APIs, and delegates; assess coverage and residual channels explicitly.
- **Applicability:** L1 explicit destinations for sensitive data; L2 controlled service access; L3 narrow semantic interfaces or no egress where stronger confidentiality is required. A0 with provider disclosure and A2/A3 tools; all lifecycle.
- **Prerequisites/type:** data classification, authenticated recipients, full-route mediation; **hard bounded egress control**; probabilistic DLP remains **defense-in-depth**. Evidence: [B-S03](https://www.anthropic.com/engineering/how-we-contain-claude), [B-S09](https://learn.chatgpt.com/docs/cloud/internet-access).

### B-C06 — Preserve context trust across delegation and persistence

- **Threat/property:** untrusted results become privileged instructions or acquire trusted labels; derived data cannot silently gain authority or lose confidentiality restrictions.
- **Enforcement:** trusted orchestration/policy middleware, authenticated label issuers, isolated processing of untrusted content, and tool-side checks.
- **Agent bypass:** unlabeled sources, compaction, cross-agent state, or model-chosen declassification may defeat propagation; no model-only implementation qualifies.
- **Verification:** seed hostile and confidential test content; follow labels through summaries, memory, delegation, and tool sinks; test label downgrade and approval paths.
- **Applicability:** L1 distinguish trusted configuration from input; L2 isolate mixed-trust context; L3 validated propagation or deliberately segregated workflows. A0–A3; all lifecycle.
- **Prerequisites/type:** source classification, orchestration integrity, complete mediation; experimental label tooling is **a candidate boundary needing proof**, while prompt instructions are **defense-in-depth**. Evidence: [B-S18](https://learn.microsoft.com/en-us/agent-framework/agents/security).

### B-C07 — Record enforcement events and support independent revocation

- **Threat/property:** consequential actions become unattributable or continue after compromise; operators can reconstruct and terminate delegated authority.
- **Enforcement:** policy/identity/execution services export protected events; an external operator revokes credentials, sessions, and queued work.
- **Agent bypass:** local log rewriting, unlogged alternate tools, persistent child jobs, or cached tokens can defeat the outcome.
- **Verification:** correlate task/identity/policy/artifact/action records; stop a running synthetic task and verify parent, child, queued, and resumed actions lose authority.
- **Applicability:** L1 consequential-action audit and revocation; L2 cross-service correlation; L3 protected evidence with tested bounded revocation delay. A2/A3 and persistent A1 automation; all lifecycle.
- **Prerequisites/type:** trusted time/identity, service logging, credential lifecycle; audit is **detective evidence**, revocation is a **capability boundary**. Evidence: [B-S17](https://learn.microsoft.com/en-us/azure/security/fundamentals/shared-responsibility-ai-agent), [B-S19](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/policy.html).

## 9. Conflicts, uncertainties, and targeted follow-up

**FACT — Sources qualify earlier broad language.** Anthropic's 2025 sandbox announcement uses strong isolation language; the accessed technical documentation explicitly describes incomplete isolation and bypass-relevant exceptions. This supports reading current limitation sections alongside launch claims, not declaring that OS isolation never works. [B-S02](https://www.anthropic.com/engineering/claude-code-sandboxing), [B-S04](https://code.claude.com/docs/en/sandboxing)

**FACT — Documented policy is version-dependent.** Gemini's policy page contains inconsistent numerical tier examples despite a clear stated admin-over-user ordering. Claude documentation references behavior changes across 2.1.x releases; OpenAI identifies unsupported controls in older clients. **RECOMMENDATION:** test precedence on the selected release rather than normalizing conflicting examples into a claimed guarantee. [B-S15](https://geminicli.com/docs/reference/policy-engine/), [B-S05](https://code.claude.com/docs/en/settings), [B-S10](https://learn.chatgpt.com/docs/enterprise/managed-configuration)

**INFERENCE — Deterministic enforcement has a limited meaning.** It can mean that the same authorization inputs produce the same decision. It does not establish authentic identity, accurate resource resolution, correct labels, complete interception, or trustworthy inputs from probabilistic classifiers. Generated policies require review of their actual semantics. [B-S18](https://learn.microsoft.com/en-us/agent-framework/agents/security), [B-S19](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/policy.html), [B-S21](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/policy-understanding-cedar.html)

**OPEN QUESTIONS for Wave 1.5:**

1. For representative pinned releases, which setup, MCP, browser, extension, native-app, and delegation paths remain outside mandatory policy? Produce a tested coverage matrix.
2. Can policy, hooks, credentials, and trusted test definitions survive a fully hostile workspace, including writable interpreters, config merging, symlinks, environment variables, caches, and privileged sockets?
3. Which release systems bind human approval to exact artifacts and destinations, and invalidate it on mutation, expiry, replay, or delegation?
4. Can information-flow labels retain meaning across summarization, memory, concurrent subagents, remote tools, and approved declassification without disabling useful work?
5. What maximum revocation delay and residual authority remain for child processes, queues, cached tokens, and offline clients?
6. Which evidence can providers expose without leaking sensitive prompts/source into telemetry, and what can an assessor independently verify?

### Coverage and access limitations

**Playbook inspection scope — completed 2026-09-26 UTC:** The first pass read substantial sections but left intervening material and the final maintenance/closing passages uninspected. A bounded follow-up completed the available article text, code examples, tables, and captions from the introduction through “Resources and acknowledgments.” Newly read portions include Plan's intake/prerequisites; Design's prompt/governance; Build's detailed plan steps, legacy-system sidebar, skills setup, build-time hooks, and parallel-session instructions; Test's feedback-loop instructions and full continuous-evaluation example; Deploy's detailed review and CI/CD implementation; Maintain's remaining introduction, all recurring-scan instructions/governance/measures, and “Claude on call with Claude Tag”; and the closing text/resource list. Decorative/site-navigation material was excluded. Image pixels were not separately inspected; only captions and extracted text were used. Linked technical references retain the individual inspection scopes recorded in B-sources.md.

**Effect of completed inspection:** The core findings, taxonomy recommendations, and seven candidate controls remain unchanged. The comparison now explicitly acknowledges that existing systems of record and conventional scanners are already accommodated. Claims about missing boundaries remain assessment questions or analysis of specific examples, not assertions that the full guide or vendor lacks protections.

**Inaccessible or uninspected primary material:** No separately verified PDF of the playbook title was located. Direct shell retrieval failed first because restricted networking prevented DNS resolution and then because the official site returned HTTP 403; web retrieval still exposed the cited official HTML. Anthropic's separate [Zero Trust landing page](https://claude.com/blog/zero-trust-for-ai-agents) links a PDF; that PDF was not inspected and supplies no detailed evidence here. FIDES' linked research paper and implementation were not audited. Searches surfaced OpenAI whitepapers, but their full contents were not inspected and their claims are not used. Microsoft Learn displayed a generic authorization banner on Agent Safety while making its substantive article text readable; no inaccessible content is inferred.

**Documentation scope:** OpenAI local discovery found the documentation skill and references but no local architecture manual resolving these questions; official documentation was then opened. The former `/codex/security` URL redirects to the vulnerability-scanning product, so this report cites the actual approvals/security documentation. Linked pages were read selectively for the stated mechanisms and limitations; whole documentation sites were not audited. No vendor binary, cloud tenant, or exploit was tested. This report establishes documented patterns and verification targets, not product certifications.

## 10. Primary-source bibliography

The source fragment [B-sources.md](sources/B-sources.md) is the authoritative bibliography for **B-S01–B-S21**. It records organizations, exact titles and URLs, known publication/update dates, version caveats, claim locators, verification status, and framework relevance. Every source used for substantive product claims was opened; search snippets and unopened adjacent material are excluded as primary evidence.
