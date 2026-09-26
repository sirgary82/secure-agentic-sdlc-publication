# Agent Capability Levels

- **A0 Assist:** consumes permitted context and recommends/produces content; cannot directly alter authoritative artifacts, execute, or cause external effects.
- **A1 Modify:** creates/alters artifacts; changes remain non-authoritative until another mechanism accepts them.
- **A2 Execute:** invokes commands, tools, code, package managers, tests, browsers, APIs or other execution mechanisms.
- **A3 Act:** causes consequential external effects such as merge, publish, sign, deploy, production change, policy/identity change, external communication or equivalent actions.

Classify by maximum **effective** reachable capability, including delegation chains. If an A1 agent can modify a workflow that automatically executes with privilege, threat-model the effective A2/A3 capability.
