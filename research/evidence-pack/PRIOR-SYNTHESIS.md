# Prior Synthesis — Working Hypotheses

**Not authoritative source claims.** Confirm, revise or reject during reconciliation.

H01 — Secure foundations first: You cannot build a secure agentic SDLC on top of an insecure human SDLC.

H02 — Intent is not authorization: model output is untrusted intent; consequential authorization belongs in an external enforcement boundary.

H03 — Assume agent compromise: architecture should remain acceptably contained if the agent follows malicious instructions perfectly.

H04 — Least capability: separately restrict observe/read, modify, execute and externally act. Current hypothesis A0 Assist → A1 Modify → A2 Execute → A3 Act. Classify effective reachable capability, including indirect CI/delegation paths.

H05 — Entire-toolchain containment: sandboxing only the nominal agent shell is insufficient when Git, package managers, hooks, MCP, compilers, browsers or helper services can escape the assumed boundary.

H06 — Verify at execution: version/pinning/approval metadata is not necessarily provenance evidence for the artifact/state actually executed.

H07 — Approved destination != approved exfiltration path: egress decisions may require tenant/repository/namespace/resource/operation identity, not just domain allowlists.

H08 — Valid credential != valid consequential authorization: short-lived/scoped identity, deterministic authorization and sometimes fresh human presence are distinct controls.

H09 — AI component admission: MCP servers, plugins, skills, agent definitions and instruction artifacts are supply-chain components and may require version-bound admission, revalidation and behavioral testing.

H10 — Independent assurance: the same agent/context should not be sole creator, verifier and approver. Agentic verification complements conventional deterministic gates.

H11 — Agent-native telemetry: audit must cover behavior before the resulting commit/artifact, ideally identity→session→model→tool→target→result.

H12 — Classification drives permitted autonomy: source/data/function criticality should constrain model/provider/tool/destination and agent capability.

H13 — New capability = new trust boundary until reviewed: approval of an AI product is not blanket approval for future models/features/tools.

H14 — High assurance changes attacker capability, not checkbox count: L3 should emphasize fail-closed containment, strong provenance, ephemeral/scoped identity, deterministic authorization, independent verification and evidence.

Provisional dimensions to challenge:
Lifecycle: Plan→Design→Build→Test→Deploy→Maintain
Domains: Code & Data; Identity & Access; AI/Agents/Tools; Execution; Network; Supply Chain; Verification; Runtime/Monitoring/Response
Assurance: L1 Baseline; L2 Hardened; L3 High Assurance
