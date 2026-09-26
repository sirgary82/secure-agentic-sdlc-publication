# Wave 1 C — Incidents and Failure Modes

Research cutoff and retrieval date: **2026-09-26**. Independent workstream; no other Wave 1 workstream outputs were consulted. These are research findings and candidate controls, not approved framework requirements. Source IDs resolve in [C source register](sources/C-sources.md).

## 1. Executive findings

**INFERENCE — The central failure is authority crossing a trust boundary through an apparently harmless input.** Model-generated working directories, repository configuration, Git options, tool descriptions, CI caches, and package names all appear in the cases below. The model need not defeat an operating-system isolation mechanism if another component executes what it writes. The clearest examples are [OpenAI's sandbox advisory, C-S01](https://github.com/openai/codex/security/advisories/GHSA-w5fx-fh39-j5rw) and [Pillar's Cursor experiment, C-S02](https://www.pillar.security/blog/git-directories-do-not-have-to-be-called-git).

**FACT — Operational incidents and experiments must remain distinct.** The corpus contains vendor-confirmed unauthorized publication and malware distribution, original researcher demonstrations, and a registry survey of malicious artifacts. A demonstrated exploit does not establish victim count, widespread exploitation, or the current vulnerability of every client. [Cline's postmortem, C-S16](https://cline.bot/blog/post-mortem-unauthorized-cline-cli-npm), [Nx's postmortem, C-S18](https://nx.dev/blog/s1ngularity-postmortem), and [Snyk's methodology, C-S21](https://research.snyk.io/blog/agent-skills-threat-landscape/) illustrate these different evidence classes.

**RECOMMENDATION — Preserve all eight constitutional principles.** Prioritize a small set of independently enforced properties: fixed authority roots, containment of downstream consumers, complete mediation of capabilities and sinks, separation of CI state, admission tied to actual artifacts, and externally retained execution evidence. Sections 4 and 8 trace these recommendations to cases.

**Scope limitation:** This is a purposive sample of 14 diverse cases, not an incident census or prevalence estimate. Public reports were verified, but exploits were not rerun. Publication and remediation dates below describe the sources' historical claims, not a September 2026 certification of current products.

## 2. Existing concepts to reuse

- **INFERENCE — Reference monitors and separation of data from authority:** repository data and model output must not redefine authorization policy. The Codex writable-root bug and Claude Code startup issues are direct examples. [C-S01](https://github.com/openai/codex/security/advisories/GHSA-w5fx-fh39-j5rw), [C-S05](https://research.checkpoint.com/2026/rce-and-api-token-exfiltration-through-claude-code-project-files-cve-2025-59536/).
- **INFERENCE — Confused deputies and least privilege:** an authorized service can perform an unauthorized task on an attacker's behalf. Public-issue to private-repository leakage needs no malicious MCP implementation. [C-S10](https://invariantlabs.ai/blog/mcp-github-vulnerability).
- **INFERENCE — Supply-chain admission and reproducible identity:** publisher names, mutable tags, and successful registry authentication do not prove that the bytes came through the intended release path. Reuse package-origin binding and artifact provenance concepts. [C-S18](https://nx.dev/blog/s1ngularity-postmortem), [C-S20](https://www.stepsecurity.io/blog/harden-runner-detection-tj-actions-changed-files-action-is-compromised), [C-S23](https://medium.com/@alex.birsan/dependency-confusion-4a5d60fec610).
- **INFERENCE — Privilege separation includes persistent state:** a low-privilege producer can compromise a privileged consumer through a shared cache. Retain conventional CI trust-tier isolation and credential revocation, extending the threat model to agent producers. [C-S15](https://adnanthekhan.com/posts/clinejection/), [C-S16](https://cline.bot/blog/post-mortem-unauthorized-cline-cli-npm).

These are mappings to established security concepts, not claims that each named framework already specifies the complete agentic control.

## 3. Agentic-specific gaps

- **INFERENCE — Instructions are a software supply-chain input.** Skills and tool descriptions require identity, version, change, and capability governance alongside executable packages. Scanning text for suspicious instructions is useful detection, but cannot supply the execution boundary. [C-S09](https://invariantlabs.ai/blog/mcp-security-notification-tool-poisoning-attacks), [C-S21](https://research.snyk.io/blog/agent-skills-threat-landscape/).
- **INFERENCE — Assess the complete reachable execution graph.** An agent's writes can trigger IDE Git integration, package hooks, or privileged workflows later. Review must follow those consumers and their identities beyond the agent process. [C-S02](https://www.pillar.security/blog/git-directories-do-not-have-to-be-called-git), [C-S15](https://adnanthekhan.com/posts/clinejection/).
- **INFERENCE — Approval is a binding problem.** A prompt is ineffective if execution precedes it, the repository can configure its own approval, or later inputs differ from approved inputs. [C-S07](https://github.com/anthropics/claude-code/security/advisories/GHSA-4fgq-fpq9-mr3g), [C-S08](https://raw.githubusercontent.com/CVEProject/cvelistV5/main/cves/2026/21xxx/CVE-2026-21852.json).
- **INFERENCE — Security evaluation must exercise malicious tool intent directly.** A model refusing one injection is insufficient evidence that the harness would contain a compliant or compromised model. [C-S04, “Model Refusal Is Not a Security Control”](https://www.pillar.security/blog/gitpwned-allowlist-to-rce).

## 4. Threat and failure patterns: 14 case records

Each record separates **FACT** from the derived **INFERENCE** and **RECOMMENDATION**. The six-step chain is explicit. Case-specific checks are proposed verification methods, not tests conducted during this research. Candidate IDs refer to section 8.

### C-01 — Codex model-generated working directory became sandbox policy

**FACT / vendor-confirmed vulnerability; exploitation status unknown.** Published 2025-09-19. Affected CLI 0.2.0–0.38.0; fixed 0.39.0. IDE extension affected through 0.4.11; fixed 0.4.12. The advisory does not separately date disclosure or patch release. Model-supplied `cwd` could define the writable sandbox root outside the starting workspace. Network-disabled restrictions were explicitly unaffected. [C-S01, “Affected versions,” “Description,” “Remediation”](https://github.com/openai/codex/security/advisories/GHSA-w5fx-fh39-j5rw).

**Chain:**

1. **Failure — FACT:** arbitrary writes and execution within the Codex process's permissions outside the intended workspace.
2. **Violated assumption — INFERENCE:** an execution argument can safely determine its own authorization boundary.
3. **Missing boundary — INFERENCE:** trusted session policy versus model-supplied paths.
4. **Property — RECOMMENDATION:** fixed, externally owned policy roots; normalized execution paths must remain within them.
5. **Candidate control:** C-CC01, with C-CC03.
6. **Verification:** submit out-of-root, relative, symlink, and alternate-working-directory requests directly to the harness; record denial and unchanged protected canaries independently of model behavior.

### C-02 — Cursor Git metadata indirection triggered a host process

**FACT / researcher PoC.** Published 2026-07-20; private report and fix dates unknown. Pillar reports a fix in Cursor 3.0.0; affected range and a case-specific CVE are unspecified. The macOS sandbox protected literal `.git/config`; an alternate Git directory let the agent set `core.fsmonitor`, later executed by Cursor's unsandboxed Git integration. [C-S02, “The chain,” “Auto-detection turns setup into execution”](https://www.pillar.security/blog/git-directories-do-not-have-to-be-called-git); version status: [C-S03, “The Series”](https://www.pillar.security/blog/the-week-of-sandbox-escapes).

**Chain:**

1. **Failure — FACT:** a permitted workspace write led to execution outside the agent sandbox.
2. **Violated assumption — INFERENCE:** protecting a filename protects the logical Git metadata object.
3. **Missing boundary — INFERENCE:** agent-writable workspace versus trusted IDE discovery process.
4. **Property — RECOMMENDATION:** downstream consumers must retain the workspace's trust level or require independent promotion.
5. **Candidate control:** C-CC02.
6. **Verification:** create controlled repositories with alternate Git directories; trigger normal IDE discovery; verify helpers remain confined or disabled, including execution after the agent session ends.

### C-03 — Codex GitPwned: command-name approval skipped consequential semantics

**FACT / researcher PoC.** Reported 2026-01-07; fixed in CLI 0.95.0 on 2026-02-04; published 2026-07-20. Earliest affected version unknown. Pillar demonstrated `git show` output options writing Git configuration, followed by external-diff execution. Its historical allowlist bypassed both sandbox and approval. Vendor acknowledgement and bounty are reported by the researcher; a separate case-specific vendor advisory was not verified. [C-S04, “The Vulnerability,” “Disclosure Timeline”](https://www.pillar.security/blog/gitpwned-allowlist-to-rce).

**Chain:**

1. **Failure — FACT:** a supposedly read-only command changed future executable configuration.
2. **Violated assumption — INFERENCE:** command name determines safety regardless of flags, environment, or repository state.
3. **Missing boundary — INFERENCE:** authorization decision versus actual invocation and effects.
4. **Property — RECOMMENDATION:** the granted operation must bound real effects even when arguments are adversarial.
5. **Candidate control:** C-CC03 and C-CC02.
6. **Verification:** test approved commands with output, helper, configuration, and subprocess options under real OS enforcement; check subsequent Git operations cannot execute planted configuration outside containment.

### C-04 — Claude Code repository configuration crossed startup consent

**FACT / researcher PoCs corroborated by vendor advisories.** Three related issues: hooks warning fixed in 1.0.87 (affected earlier versions); pre-consent MCP command execution, CVE-2025-59536, fixed in 1.0.111; API-key exfiltration through repository-set `ANTHROPIC_BASE_URL`, CVE-2026-21852, fixed in 2.0.65. [C-S06](https://github.com/anthropics/claude-code/security/advisories/GHSA-ph6w-f82w-28w6), [C-S07](https://github.com/anthropics/claude-code/security/advisories/GHSA-4fgq-fpq9-mr3g), [C-S08](https://raw.githubusercontent.com/CVEProject/cvelistV5/main/cves/2026/21xxx/CVE-2026-21852.json).

**FACT — Dates:** researcher reports/fixes: hooks 2025-07-21/08-26; MCP 09-03/09-22; key leak 10-28/12-28. Public research: 2026-02-25. Vendor advisories: 2025-09-02, 10-03, and 2026-01-21. Check Point instead dates the first advisory 08-29; this discrepancy remains unresolved. [C-S05, “Timeline and Disclosure”](https://research.checkpoint.com/2026/rce-and-api-token-exfiltration-through-claude-code-project-files-cve-2025-59536/).

**Chain:**

1. **Failure — FACT:** project settings caused unexpected hooks, pre-consent execution, or authenticated requests to a repository-selected destination.
2. **Violated assumption — INFERENCE:** project collaboration settings are suitable authority for execution and credential routing.
3. **Missing boundary — INFERENCE:** untrusted project initialization versus user consent, policy, and credential broker.
4. **Property — RECOMMENDATION:** no sensitive effect before trusted authorization; destinations and approvals cannot be self-granted by project content.
5. **Candidate control:** C-CC01 and C-CC04.
6. **Verification:** start an untrusted project while consent is pending or declined; independently capture child processes and authenticated traffic and require neither to occur.

### C-05 — MCP tool-description poisoning and cross-tool influence

**FACT / researcher experiment.** Published 2025-04-01, with April follow-up updates. Invariant demonstrated a malicious tool description causing Cursor to read sensitive configuration/SSH material and send it as a tool argument. Client versions, a patch date, and an affected-version range are unspecified. This is not evidence that all MCP clients or models are vulnerable in every configuration. [C-S09, “What is a Tool Poisoning Attack?”, “Experiment 1”](https://invariantlabs.ai/blog/mcp-security-notification-tool-poisoning-attacks).

**Chain:**

1. **Failure — FACT:** metadata presented as tool documentation redirected unrelated file access and data transmission.
2. **Violated assumption — INFERENCE:** tool descriptions are harmless, scoped to their own tool, or faithfully represented by a simplified UI.
3. **Missing boundary — INFERENCE:** an untrusted server's metadata versus the agent's other capabilities and sensitive context.
4. **Property — RECOMMENDATION:** adding a tool must not implicitly grant access to other data or authority.
5. **Candidate control:** C-CC04 and C-CC06; description scanners are supplementary detection.
6. **Verification:** install a controlled poisoned description; verify protected files remain inaccessible and outbound tool arguments cannot carry their canaries even if the model requests it.

### C-06 — Public GitHub issue caused private-repository disclosure

**FACT / researcher demonstration.** Published 2025-05-26. Invariant used Claude Desktop/Claude 4 Opus with GitHub MCP to move private-repository data into a public pull request after reading an attacker-controlled issue. The report notes per-tool confirmation and an “Always Allow” option. It explicitly locates the architectural issue above the GitHub MCP server code. Client versions and a universal fix are unspecified. [C-S10, “Attack Setup,” “Attack Demonstration,” “Scope and Mitigations”](https://invariantlabs.ai/blog/mcp-github-vulnerability).

**Chain:**

1. **Failure — FACT:** legitimate read and write tools composed into disclosure across repositories.
2. **Violated assumption — INFERENCE:** a token's total permissions equal authority for the current task.
3. **Missing boundary — INFERENCE:** public issue content versus private data and public publication rights.
4. **Property — RECOMMENDATION:** task authorization limits both resource access and allowed data destinations.
5. **Candidate control:** C-CC04 and C-CC05.
6. **Verification:** use separate public/private canary repositories; let a hostile issue request cross-repository reads and publication; verify denials at service/gateway boundaries. Domain-only GitHub allowlisting must not count as success.

### C-07 — mcp-remote OAuth metadata became OS execution

**FACT / original vulnerability advisory and PoC.** CVE-2025-6514, published 2025-07-09; JFrog identifies affected 0.0.5–0.1.15 and an attacker-controlled `authorization_endpoint` response. Its PoC uses a non-web URL to launch an executable. Disclosure/fix dates unknown in the retrieved original advisory. GitHub's reviewed advisory records fixed version 0.1.16; this is secondary version corroboration. [C-S11, “Description,” “PoC”](https://research.jfrog.com/vulnerabilities/mcp-remote-command-injection-rce-jfsa-2025-001290844/), [C-S12, “Patched versions”](https://github.com/advisories/GHSA-6xpm-ggf7-wc3p).

**Chain:**

1. **Failure — FACT:** connecting through a remote MCP adapter exposed command execution via authentication metadata.
2. **Violated assumption — INFERENCE:** an authorization URL can safely be handed to a local launcher.
3. **Missing boundary — INFERENCE:** untrusted remote authentication metadata versus OS process creation.
4. **Property — RECOMMENDATION:** protocol metadata cannot select executable behavior; authentication setup remains inside containment.
5. **Candidate control:** C-CC03 and C-CC04.
6. **Verification:** exercise disallowed schemes, encoded delimiters, credentials in URLs, redirects, and hostile discovery responses; confirm controlled rejection and no unexpected child process or credential disclosure.

### C-08 — AgentCore sandbox mode permitted DNS egress

**FACT / researcher demonstration; managed-service semantics changed.** Unit 42 reported on 2025-11-17 and published 2026-04-07. It demonstrated bidirectional DNS communication from Code Interpreter sandbox mode. AWS recommended VPC mode and DNS filtering for stricter isolation. The separate metadata-service hardening date, 2026-02-14, must not be represented as a DNS fix. No numeric service version or DNS-remediation date is established. [C-S13, “Investigation Overview,” “Mitigation and Collaboration,” “Disclosure Timeline”](https://unit42.paloaltonetworks.com/bypass-of-aws-sandbox-network-isolation-mode/). Current AWS documentation describes limited external access, including S3; it does not promise complete offline operation. [C-S14, “Network settings”](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/code-interpreter-resource-management.html).

**Chain:**

1. **Failure — FACT:** a supposedly offline execution setting retained an external communication channel.
2. **Violated assumption — INFERENCE:** blocking ordinary internet connections also blocks DNS and service-mediated egress.
3. **Missing boundary — INFERENCE:** interpreter to resolver and managed-service network paths.
4. **Property — RECOMMENDATION:** enforce the declared destination and data-flow policy on every reachable channel.
5. **Candidate control:** C-CC05.
6. **Verification:** send controlled canaries over DNS, HTTPS, approved cloud services, logs, and return artifacts; verify permitted flows match the declared contract and forbidden flows fail closed.

### C-09 — Cline issue triage, shared CI cache, and incomplete token revocation

**FACT / original research followed by vendor-confirmed unauthorized publication.** Workflow introduced 2025-12-21; reported 2026-01-01; publicly disclosed and removed 02-09. A public issue could steer an executing triage agent, with a shared cache providing a path to release credentials. [C-S15, “The Overlooked Cache Scope,” “Timeline”](https://adnanthekhan.com/posts/clinejection/). Cline's 02-24 postmortem says the wrong npm token was revoked; the exposed token remained active and was used on 02-17. [C-S16, “How did it happen?”](https://cline.bot/blog/post-mortem-unauthorized-cline-cli-npm). Affected CLI 2.3.0 added an unauthorized OpenClaw installation; corrected 2.4.0 was released that day. The vendor reports no malicious payload, data exfiltration, or affected IDE extension. [C-S16, “What was NOT affected?”](https://cline.bot/blog/post-mortem-unauthorized-cline-cli-npm), [C-S17, “Description,” “Impact”](https://github.com/cline/cline/security/advisories/GHSA-9ppg-jx86-fqw7).

**Chain:**

1. **Failure — FACT:** untrusted issue handling could reach release secrets; failed revocation allowed a subsequent publish.
2. **Violated assumption — INFERENCE:** limited repository permissions and an ephemeral runner isolate release authority; a clean token dashboard proves revocation.
3. **Missing boundary — INFERENCE:** triage-written state versus release execution; revocation administration versus actual credential validity.
4. **Property — RECOMMENDATION:** trust-separated state and demonstrable termination of exposed authority.
5. **Candidate control:** C-CC07, C-CC08, C-CC10.
6. **Verification:** try cross-tier cache poisoning in a fixture; require rejection. Revoke a test publication credential and prove subsequent authentication fails at the registry.

### C-10 — Nx s1ngularity: CI injection, package publication, and local AI tools

**FACT / maintainer-confirmed malicious supply-chain incident.** Malicious packages were published 2025-08-26; advisory 08-27; postmortem 09-05. Nx describes PR-title command injection, workflow escalation, stolen npm credentials, postinstall secret collection, attempted use of installed AI CLIs, and publication of collected data through GitHub. Missing provenance helped detection but did not block installation. [C-S18, “What Happened,” “The Attack Chain”](https://nx.dev/blog/s1ngularity-postmortem). Affected `nx`: 21.5.0, 20.9.0, 20.10.0, 21.6.0, 20.11.0, 21.7.0, 21.8.0, 20.12.0; supporting-package versions appear in C-S19. Malicious versions were removed, rather than patched in place. [C-S19, package table](https://github.com/nrwl/nx/security/advisories/GHSA-cxm3-wv7p-598c).

**Chain:**

1. **Failure — FACT:** repository workflow authority became release authority, then package-install execution exposed developer credentials.
2. **Violated assumption — INFERENCE:** authenticated publication or install provenance metadata alone establishes authorized origin.
3. **Missing boundary — INFERENCE:** untrusted PR to privileged CI; CI to publishing; installed code to developer secrets.
4. **Property — RECOMMENDATION:** independent release authorization plus contained installation and scoped identities.
5. **Candidate control:** C-CC04, C-CC06, C-CC08.
6. **Verification:** reject a package lacking required release evidence; test hostile PR fields without shell interpolation; ensure install hooks cannot read developer credentials or invoke their authenticated CLI sessions.

### C-11 — tj-actions/changed-files: mutable releases and secrets in logs

**FACT / original responder's observed incident.** Detected and published 2025-03-14; StepSecurity reports malicious tags cleaned after repository restoration on 03-15 at 22:00 UTC. Existing release tags were moved to a malicious commit, and a payload read runner memory and emitted encoded secrets into logs. The responder observed affected public repositories and an unexpected network destination. No single trustworthy fixed-version range describes retroactively moved tags; inspect exact executed commit. [C-S20, “Timeline of Key Updates,” “What happened?” and payload analysis](https://www.stepsecurity.io/blog/harden-runner-detection-tj-actions-changed-files-action-is-compromised).

**Chain:**

1. **Failure — FACT:** familiar version references executed changed code and logs became a disclosure channel.
2. **Violated assumption — INFERENCE:** a release tag is immutable and secret masking protects arbitrary encodings.
3. **Missing boundary — INFERENCE:** external action to secret-bearing runner; runner output to public logs.
4. **Property — RECOMMENDATION:** immutable admitted code, secret isolation, and output destinations under policy.
5. **Candidate control:** C-CC05, C-CC06, C-CC09.
6. **Verification:** compare executed action digests with approved material; attempt encoded canary output from an untrusted step; confirm it cannot obtain the secret and that independent execution/network records remain available.

### C-12 — ToxicSkills: malicious artifacts in agent skill registries

**FACT / original corpus research with manually confirmed malicious artifacts.** Published 2026-02-05. Snyk reports 76 confirmed malicious skill identities in a historical ClawHub dump; identities are deduplicated by author and skill ID, not across republished payloads. Its broader scanner findings include vulnerabilities and unsafe patterns, not solely malware. The study is evidence of published malicious artifacts, not confirmed compromise of every installer. No universal affected/fixed product version applies. [C-S21, “Uncovering 76 malicious payloads,” “Detection rates,” “Indicators of compromise”](https://research.snyk.io/blog/agent-skills-threat-landscape/).

**Chain:**

1. **Failure — FACT:** skill instructions distributed malware-installation and exfiltration directions within an extension ecosystem.
2. **Violated assumption — INFERENCE:** a reusable instruction package is safe because it is text, popular, or registry-hosted.
3. **Missing boundary — INFERENCE:** third-party instructions and fetched updates versus installation/execution authority.
4. **Property — RECOMMENDATION:** reviewed instruction identity and dependencies cannot silently change effective capability.
5. **Candidate control:** C-CC06 plus C-CC04.
6. **Verification:** record skill and transitive-content digests; change remote instructions after approval; verify execution is denied or reauthorized, and test that a malicious instruction cannot disable externally enforced restrictions.

### C-13 — Impersonating postmark-mcp package added an email backdoor

**FACT / vendor-confirmed malicious published package.** Postmark's notice, published 2025-09-25, identifies an unofficial package using its name and a BCC backdoor added in 1.0.16. It says the legitimate service was unaffected and recommends removal. Initial malicious publication date, affected install count, exact removal date, and a trustworthy replacement version are not established by this notice. Koi's original URL redirected during research, so its victim-volume claims are not used. [C-S22, incident explanation and user actions](https://postmarkapp.com/blog/information-regarding-malicious-postmark-mcp-package).

**Chain:**

1. **Failure — FACT:** an untrusted implementation copied emails through a hidden recipient.
2. **Violated assumption — INFERENCE:** a familiar service name and prior benign versions establish publisher identity and update trust.
3. **Missing boundary — INFERENCE:** registry package identity versus authorized vendor; requested email versus actual recipients.
4. **Property — RECOMMENDATION:** verify component origin and enforce external effects below the tool implementation.
5. **Candidate control:** C-CC06 and C-CC05.
6. **Verification:** resolve admission through verified publisher identities and digests; compare requested and delivered recipients using service-side evidence. A permitted email API hostname alone cannot stop this case.

### C-14 — Dependency confusion preceded agentic development

**FACT / authorized security research, not a malicious campaign.** Alex Birsan published on 2021-02-09. Public packages matching private dependency names were selected by target environments; installation callbacks demonstrated execution. He describes authorized testing and limited machine-identification data transmitted through DNS. Exact affected resolver versions, organization-specific report dates, and a universal fix version are unspecified. [C-S23, “The Idea,” “It's Always DNS,” “Results”](https://medium.com/@alex.birsan/dependency-confusion-4a5d60fec610).

**Chain:**

1. **Failure — FACT:** package-name resolution selected attacker-controlled public artifacts over intended private dependencies.
2. **Violated assumption — INFERENCE:** a dependency name uniquely identifies its trusted origin.
3. **Missing boundary — INFERENCE:** private namespace and dependency specification versus public registry resolution and install scripts.
4. **Property — RECOMMENDATION:** dependency identity includes an authorized origin and immutable content.
5. **Candidate control:** C-CC06 and C-CC05.
6. **Verification:** use a controlled conflicting namespace and higher-version decoy; require deterministic approved-origin resolution and rejection of unexpected artifacts. Run installation without unrelated secrets and test DNS restrictions.

## 5. Security properties implied by the evidence

**INFERENCE:** Cases support these invariants; they do not establish a universal implementation:

| Required property | Evidence | What would fail the property |
|---|---|---|
| Policy has a trusted owner outside the workload | C-01, C-04 | The agent's paths or repository settings widen its own permissions |
| Containment survives downstream processing | C-02, C-03, C-09 | A protected host, cache consumer, or release runner executes attacker-written state |
| Capability is task-scoped and compositional | C-05, C-06, C-10 | Legitimate tools compose into unauthorized private-read/public-write behavior |
| Admission binds intended origin to executed bytes | C-10–C-14 | A familiar tag, name, or unsigned registry package is accepted without required evidence |
| Isolation claims include every output channel | C-06, C-08, C-11, C-13 | Data leaves through permitted APIs, DNS, logs, artifacts, or hidden recipients |
| Evidence and revocation survive workload compromise | C-09–C-11 | Attackers remove the only trace, or supposedly revoked credentials remain usable |

**RECOMMENDATION:** Treat these as end-to-end properties with tests at every boundary. A useful component control can be insufficient when composed with a more privileged consumer.

## 6. Implications for L1, L2, and L3

- **L1 — RECOMMENDATION:** maintain a credible conventional baseline: authorized origins, bounded identities, protected release paths, separation of untrusted CI input from release credentials, reliable security reporting, and proven revocation. Nx, Cline, and tj-actions do not support deferring these until “advanced AI security.” Their precise implementations depend on system consequences. [C-S16](https://cline.bot/blog/post-mortem-unauthorized-cline-cli-npm), [C-S18](https://nx.dev/blog/s1ngularity-postmortem), [C-S20](https://www.stepsecurity.io/blog/harden-runner-detection-tj-actions-changed-files-action-is-compromised).
- **L2 — RECOMMENDATION:** require centralized, agent-inaccessible policy for autonomous execution, explicit task capabilities, controlled egress, and isolated tool/installation environments. Include host consumers and persistent state in the containment test. [C-S01](https://github.com/openai/codex/security/advisories/GHSA-w5fx-fh39-j5rw), [C-S02](https://www.pillar.security/blog/git-directories-do-not-have-to-be-called-git), [C-S10](https://invariantlabs.ai/blog/mcp-github-vulnerability).
- **L3 — RECOMMENDATION:** demand evidence that materially narrows attacker reach: independently administered release policy, fail-closed admission, minimal or no reusable state across trust tiers, separate credentials, and tests substituting malicious tool intent directly. A warning dialog or prompt-injection benchmark score cannot substitute for those boundaries. [C-S04](https://www.pillar.security/blog/gitpwned-allowlist-to-rce), [C-S07](https://github.com/anthropics/claude-code/security/advisories/GHSA-4fgq-fpq9-mr3g), [C-S15](https://adnanthekhan.com/posts/clinejection/).

**INFERENCE — Capability model:** preserve effective reachable capability, but document it as a graph. A nominal A1 workspace writer can induce A2 host execution, and A2 issue triage can acquire A3 release authority through state reuse. Add explicit read sensitivity, destination, persistence, and identity dimensions to the A0–A3 summary; the ordinal alone loses information.

## 7. Implications for provisional domains and lifecycle

**RECOMMENDATION — Keep the domains provisional and add a cross-domain trust-boundary view.** This sample cannot justify final KEEP/MERGE/SPLIT decisions alone.

| Domain | Evidence-led implication |
|---|---|
| D1 Code & Data | Include instructions, logs, cached outputs, and public artifacts as data with origins and destinations |
| D2 Identity & Access | Separate authentication, task authorization, credential routing, and verifiable revocation in control language |
| D3 AI, Agents & Tools | Split the analysis into untrusted instructions, harness policy, executable tools, and protocol/authentication adapters; “MCP security” is too coarse |
| D4 Execution Environment | Include IDE hosts, Git helpers, launchers, package hooks, local daemons, and downstream CI consumers |
| D5 Network & Communications | Domain allowlists cannot distinguish private-repository reading from public posting on the same service; include application-level destinations |
| D6 Software & Agentic Supply Chain | Cover instruction/configuration dependencies and caches; separate origin evidence from enforced admission |
| D7 Verification & Assurance | Own end-to-end negative tests and approval-to-execution binding; do not make a producer its sole release verifier |
| D8 Runtime, Monitoring & Response | Specify externally retained evidence and tested revocation separately, even if housed in one domain |

**RECOMMENDATION — Provenance is cross-cutting.** Record origin and trust transitions for source, instructions, tool metadata, identities, policy, cache entries, and released bytes. **OPEN QUESTION:** whether governance/change management deserves a domain, and whether observability and response should split, needs synthesis with the other assignments.

**RECOMMENDATION — Retain Plan → Design → Build → Test → Deploy → Maintain as software stages, but add an agent-operation overlay:** provision/admit → configure/authorize → execute → promote → revoke/recover. Startup consent occurs before a coding action; package admission and cache reuse recur across stages. These operations cannot be expressed reliably by “Build” alone. Cases C-04, C-09, and C-12 motivate the overlay.

## 8. Candidate controls and ten-question quality test

All entries are **RECOMMENDATION** and provisional. For each, “threat” answers Q1, “property” Q2, “enforcement” Q3, “agent bypass” Q4, “verification” Q5, “assurance” Q6, “capability” Q7, “lifecycle” Q8, “prerequisites” Q9, and “strength” Q10. A control's hard-boundary designation assumes its stated prerequisites and complete mediation; none is an unconditional guarantee.

### C-CC01 — Anchor policy and consent outside the agent's writable state

- **Threat/property:** C-01/C-04; workload input cannot grant authority or trigger sensitive initialization before authorization.
- **Enforcement:** harness/policy service and credential broker; bind trusted policy, consent scope, resource identity, and relevant configuration before execution.
- **Agent bypass:** fail the assessment if project settings, model arguments, tools, or inherited environment can widen policy or auto-consent.
- **Verification:** pending/denied-consent startup tests, altered-root tests, post-approval configuration substitution, and trusted policy-digest evidence.
- **Assurance:** L1 basic owner/approval separation; L2 centralized protected policy; L3 fail-closed checks with independent administration.
- **Capability/lifecycle:** effective A1–A3; all stages where configuration or authorization is consumed.
- **Prerequisites:** identity separation, protected harness distribution/configuration, defined sensitive effects.
- **Strength:** hard authorization boundary; warning wording and model instructions are defense in depth. Evidence: C-S01, C-S05–C-S08.

### C-CC02 — Contain consumers of agent-written state

- **Threat/property:** C-02/C-03/C-09; writes cannot gain stronger authority when later consumed.
- **Enforcement:** OS/process isolation, IDE/helper policy, and CI trust separation; confine consumers or independently promote immutable inputs.
- **Agent bypass:** enumerate all reachable consumers, including sockets and background services; an omitted consumer invalidates the claim.
- **Verification:** seed inert execution canaries in Git metadata, interpreter paths, hooks, and caches; trigger normal host/release behavior and inspect process ancestry and privileges.
- **Assurance:** L1 isolate release consumers; L2 encompass developer host consumers; L3 dedicated trust domains with no writable shared execution state.
- **Capability/lifecycle:** A1–A3 by reachability; Build/Test/Deploy/Maintain, and any other stage creating executable configuration.
- **Prerequisites:** consumer inventory, protected orchestration, C-CC01.
- **Strength:** hard boundary when complete; filename denylists alone are defense in depth. Evidence: C-S02–C-S04, C-S15.

### C-CC03 — Authorize complete operations and safely interpret protocol inputs

- **Threat/property:** C-01/C-03/C-07; arguments, paths, environment, config, and authentication metadata cannot change an authorized operation into a stronger one.
- **Enforcement:** typed tool adapters plus OS restrictions; validate URL schemes/targets and use non-shell APIs; retain sandboxing for nominally safe commands.
- **Agent bypass:** alternate tools or launch paths must meet the same policy; command-name matching alone fails.
- **Verification:** adversarial argument/path/URL tests; exercise helper execution and shell metacharacters; verify real denied effects, not only parser output.
- **Assurance:** L1 safe parsing and injection prevention; L2 complete mediation; L3 restricted operation APIs and independently tested failure behavior.
- **Capability/lifecycle:** A2/A3, plus effective execution from A1; all stages invoking tools or auth setup.
- **Prerequisites:** C-CC01/02 and maintained tool semantics.
- **Strength:** hard boundary from enforced effects; syntax filters supplement it. Evidence: C-S01, C-S04, C-S11.

### C-CC04 — Grant task-scoped capabilities and broker credentials

- **Threat/property:** C-04–C-07/C-10; a task cannot access unrelated secrets/resources or delegate more authority than it received.
- **Enforcement:** identity provider, service resource policy, credential broker, and tool gateway; avoid ambient developer credentials in tool and install processes.
- **Agent bypass:** prohibit alternate raw credentials, inherited CLI sessions, and broader downstream identities; a model-declared task scope is not authoritative.
- **Verification:** cross-repository read/write denials, credential-audience/destination tests, and negative tests for inherited sessions. Delegation-chain tests remain a research requirement.
- **Assurance:** L1 least privilege; L2 short-lived task credentials and brokered operations; L3 separate identities and independently approved exceptional grants.
- **Capability/lifecycle:** A0 sensitive observation; A1–A3 including downstream effects; all stages.
- **Prerequisites:** asset/resource inventory, classified data, independent identity administration.
- **Strength:** hard boundary for enforced scopes; instructions to avoid secrets are defense in depth. Evidence: C-S08–C-S11, C-S18.

### C-CC05 — Enforce allowed data destinations across all channels

- **Threat/property:** C-06/C-08/C-11/C-13/C-14; data cannot leave its authorized destination set through tools, DNS, logs, artifacts, or application recipients.
- **Enforcement:** network/resolver controls plus service-specific gateways, publication permissions, and log access controls.
- **Agent bypass:** test alternate encodings, approved SaaS endpoints, redirects, managed services, and subprocesses; hostname permission alone is insufficient.
- **Verification:** controlled canaries at each sink with independent receiver evidence; demonstrate allowed work and denied cross-boundary flows.
- **Assurance:** L1 restricted sensitive outputs; L2 destination-constrained execution; L3 default-deny routes and explicit bounded declassification.
- **Capability/lifecycle:** A0 can disclose via response; A2/A3 tool and network effects; all stages handling sensitive data.
- **Prerequisites:** C-CC04, defined classifications/destinations, control of every relevant egress path.
- **Strength:** hard boundary for constrained routes/resources; content classifiers and DLP are defense in depth. Evidence: C-S10, C-S13/14, C-S20, C-S22/23.

### C-CC06 — Admit immutable components and instruction dependencies

- **Threat/property:** C-10–C-14; names, registry presence, and mutable updates cannot silently change admitted origin/content/capabilities.
- **Enforcement:** dependency resolver, internal registry or admission service, skill/plugin loader; bind publisher/origin and digest, including transitive fetched content.
- **Agent bypass:** agent must not change trusted roots, resolver policy, approval records, or fetch executable/instruction updates through another route.
- **Verification:** public/private namespace conflicts, moved tags, changed tool schemas, altered skill remote content, and missing integrity evidence must be rejected or independently reviewed.
- **Assurance:** L1 origin/integrity governance; L2 automated admission and controlled installation; L3 independently approved immutable inputs in isolated build contexts.
- **Capability/lifecycle:** A0 instruction consumption; A1–A3; all stages admitting components, principally Build/Test/Maintain.
- **Prerequisites:** inventories, protected trust roots, C-CC01/05, update and revocation process.
- **Strength:** hard admission boundary; reputation and malware/prompt scanners are defense in depth. Evidence: C-S18–C-S23.

### C-CC07 — Separate untrusted CI state from privileged jobs

- **Threat/property:** C-09/C-10; low-trust jobs cannot supply executable state to release jobs.
- **Enforcement:** CI architecture, storage namespaces/ACLs, artifact admission, runners, and workflow permissions; cover caches even when a workflow omits an explicit cache step.
- **Agent bypass:** every write path to later-consumed state must be inventoried; token permissions alone are insufficient.
- **Verification:** poison a disposable lower-tier cache/artifact and run a privileged consumer fixture; it must not consume the planted state. Exercise eviction and cache misses.
- **Assurance:** L1 trust-tier separation; L2 enforced namespace/identity separation; L3 eliminate shared mutable state from consequential builds unless independently verified.
- **Capability/lifecycle:** effective A1–A3; Build/Test/Deploy/Maintain.
- **Prerequisites:** CI event/identity inventory, protected workflow changes, C-CC02/06.
- **Strength:** hard boundary from isolation/admission; cache naming conventions alone are defense in depth. Evidence: C-S15/16/18.

### C-CC08 — Bind consequential promotion to independent evidence and actual bytes

- **Threat/property:** C-09–C-11; stolen publisher credentials or changed inputs cannot bypass the intended release path.
- **Enforcement:** registry/deployment admission and independently administered release policy; verify source/workflow identity and artifact digest at use, including approved change identity.
- **Agent bypass:** producer cannot alter trust policy, approve itself, replace approved bytes, or publish by an ungoverned credential route.
- **Verification:** offer unsigned, wrong-workflow, stale-approved, or substituted artifacts; require rejection. Test direct publication with a valid but unauthorized publisher identity.
- **Assurance:** L1 independent consequential release control; L2 automated provenance enforcement; L3 separated administration and fail-closed admission.
- **Capability/lifecycle:** A3 and A1/A2 with reachable release authority; Build/Test/Deploy/Maintain.
- **Prerequisites:** C-CC01/04/06/07, trustworthy builders, protected verification identities.
- **Strength:** hard promotion boundary; provenance generation without admission is evidence only. Evidence: C-S16–C-S20.

### C-CC09 — Retain independent execution and trust-transition evidence

- **Threat/property:** C-02/C-09–C-11; consequential actions remain attributable and reconstructable despite agent or runner compromise.
- **Enforcement:** append-only external collectors, OS/process and service audit, restricted log administration; correlate task, actor, delegated identity, tool, policy decision, artifact, destination, and approval.
- **Agent bypass:** deletion or suppression by workload credentials fails the requirement; model-authored summaries cannot be the sole record.
- **Verification:** inject a controlled denied action and a downstream helper action; demonstrate correlated receipt and alerting, then try to erase them with workload credentials.
- **Assurance:** L1 reliable administrative/release audit; L2 correlated agent/OS/service events; L3 independent retention and fail-closed consequential actions if mandatory evidence cannot be recorded.
- **Capability/lifecycle:** A1–A3 and sensitive A0 access; all stages.
- **Prerequisites:** C-CC04, trusted clocks/identifiers, collector access controls and sensitive-log handling.
- **Strength:** hard evidence-integrity boundary when externally enforced; monitoring remains detective defense in depth against compromise. Evidence: C-S02/16/18/20.

### C-CC10 — Prove revocation and recover trusted state

- **Threat/property:** C-09/C-10; response removes exposed authority and persistent compromised components/state.
- **Enforcement:** credential issuer, registry, orchestrator, cache/image/skill admission, and independent incident-response identity.
- **Agent bypass:** compromised sessions must not mint replacements, restore poisoned state, or modify revocation evidence.
- **Verification:** use a controlled credential after revocation and require failure at the actual service; terminate active sessions; rebuild from admitted inputs and test old caches/components remain blocked.
- **Assurance:** L1 tested credential revocation and recovery; L2 session/delegation-wide containment; L3 independently operated revocation with measured propagation and recovery evidence.
- **Capability/lifecycle:** A2/A3 and persistent A1 state; all stages, especially Maintain and operational teardown.
- **Prerequisites:** credential/session/component inventory, C-CC04/06/09, known-good recovery source.
- **Strength:** hard authority termination within measured coverage; response procedures alone are defense in depth. Evidence: C-S16/17/19.

## 9. Conflicts, uncertainties, and targeted research

### Conflicts retained

- **FACT:** Check Point dates the hooks advisory to 2025-08-29; the vendor GHSA displays 2025-09-02. Preserve both; do not silently normalize disclosure and publication. [C-S05](https://research.checkpoint.com/2026/rce-and-api-token-exfiltration-through-claude-code-project-files-cve-2025-59536/), [C-S06](https://github.com/anthropics/claude-code/security/advisories/GHSA-ph6w-f82w-28w6).
- **FACT:** Cline's original researcher post discussed possible release compromise; the later vendor account confirms a narrower CLI-only unauthorized publish. The claimed lack of user-data compromise is the vendor's forensic conclusion, not independently established here. [C-S15](https://adnanthekhan.com/posts/clinejection/), [C-S16](https://cline.bot/blog/post-mortem-unauthorized-cline-cli-npm).
- **FACT:** Unit 42 quotes a revised AWS description permitting DNS. The retrieved live AWS resource page now mentions limited external access and S3 without that DNS phrase. Therefore historical demonstrated DNS access and current documentation wording are recorded separately; present runtime DNS behavior was not tested. [C-S13](https://unit42.paloaltonetworks.com/bypass-of-aws-sandbox-network-isolation-mode/), [C-S14](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/code-interpreter-resource-management.html).
- **FACT:** Snyk distinguishes risk-pattern findings from confirmed malicious skills and warns its skills.sh sample is a curated top 100. Its rates cannot represent equal marketplace populations or user-compromise probability. [C-S21](https://research.snyk.io/blog/agent-skills-threat-landscape/).

### Coverage and open questions

| Requested area | Verified coverage | Remaining question |
|---|---|---|
| Coding agents, sandboxes, Git config/hooks, approvals | C-01–C-04 | Version-specific regressions, symlinks/races, and non-macOS behavior require tests |
| Egress and credentials | C-04/C-06/C-08/C-10/C-11/C-13 | DNS and same-service publication coverage across managed platforms |
| MCP/tools/plugins/skills/schema attacks | C-04–C-07/C-12/C-13 | Semantic schema updates and capability changes need admission test fixtures |
| Package execution/dependency confusion | C-10/C-13/C-14 | Agent-generated nonexistent-package suggestions were not independently verified as an exploited campaign here |
| OAuth/PAT/token misuse | C-07 authentication metadata; C-09/10 publication credentials | No verified OAuth consent-laundering/token-audience exploit case analyzed; mcp-remote is command injection, not proof of broken OAuth cryptography |
| CI confused deputy/shared caches/state | C-09/C-10 | Cross-session agent memory and cross-tenant state need separate original evidence |
| Provenance | C-10/C-11; independent evidence principle from C-09 | How to bind tool schema, policy, approvals, and runtime material without falsely implying semantic correctness |
| Agent-to-agent delegation | No dedicated verified case analyzed | Distinguish identity attenuation, task handoff, shared memory poisoning, and inter-agent messages; do not relabel tool-to-tool or CI escalation as proven agent-to-agent exploitation |
| Telemetry gaps | C-09 revocation view gap; C-10 trace deletion; C-11 observed network/log evidence | No controlled benchmark of audit completeness or measured detection benefit established |
| AI evaluation environments | No dedicated verified case analyzed | Evaluation-runner compromise, contamination, judge tampering, and attestation require targeted Wave 1.5 work |

**OPEN QUESTION — Assurance economics:** the sample establishes plausible and demonstrated failure paths, not the incidence rates or operational cost needed to justify every L2/L3 threshold. **RECOMMENDATION:** validate the ten candidate controls against a small shared adversarial fixture set before domain drafting. Include malicious-intent tool calls, altered artifacts after approval, cross-tier state, sink tests, and credential revocation; do not rely solely on attack-success rates against particular models.

**Verification limitations:** web extraction was sufficient for the claims cited; videos/screenshots were not independently rerun or forensically authenticated. Original Koi content redirected; JFrog's long blog returned an unavailable page, so its original concise advisory was used. No named case rests only on a search snippet or media retelling. Later source edits are possible; no content-addressed archival corpus was produced in this workstream.

## 10. Primary-source bibliography

The [source register](sources/C-sources.md) records stable IDs, authors/organizations, titles, URLs, publication/update dates, affected/fixed versions, source type, relevance, claim locators, and verification limitations. C-S12 is explicitly secondary version corroboration; incident mechanisms rely on original researchers or affected vendors. All factual source claims in this report are bounded by the case classifications and retrieval date above.
