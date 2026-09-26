# Provisional Security Domains

These are hypotheses, not a frozen taxonomy.

1. **D1 Code & Data** — classification, context boundaries, source access, sensitive data, secrets detection, retention/training implications, destination policy.
2. **D2 Identity & Access** — human/workload/agent identity, delegation, authentication, authorization, credential lifecycle, least privilege, fresh human presence.
3. **D3 AI, Agents & Tools** — model/provider admission, agent configuration, MCP/tool/plugin/skill governance, capability registration, model routing, feature governance.
4. **D4 Execution Environment** — sandboxing, process/filesystem isolation, privilege, ephemeral environments, toolchain containment, fail-closed behavior.
5. **D5 Network & Communications** — egress/ingress, local network, service communication, destination identity, covert/transitive channels, proxies, network DLP.
6. **D6 Software & Agentic Supply Chain** — dependencies, registries, plugins, skills, MCP components, model/config artifacts, provenance, integrity, pinning, admission/revalidation.
7. **D7 Verification & Assurance** — human review, independent agents, SAST/SCA/DAST, secret scanning, tests/evals, deterministic gates, separation of duties, evidence.
8. **D8 Runtime, Monitoring & Response** — agent/tool telemetry, audit evidence, anomaly detection, containment, revocation, kill mechanisms, incident response, recovery.

## Questions Wave 1 must answer
- Should secrets/credentials be independent from Identity?
- Is D3 too broad?
- Does provenance belong in Supply Chain or cut across all domains?
- Should observability be separate from response?
- Where should governance/change management live?
- Can an organization satisfy all domains while retaining an unsafe trust boundary?
