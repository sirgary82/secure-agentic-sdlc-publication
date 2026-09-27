# Secure Agentic SDLC Framework

**Status:** Architecture v0.1 — FROZEN. Human approval adopted the Wave 1.5 architecture. The framework is unreleased; controls remain under development and the catalog is empty. The approved architecture is the basis for a future Wave 2; this adoption does not begin or authorize Wave 2 work.

This vendor-neutral framework defines security and assurance conditions for software development in which AI agents can read and modify code, execute tools, use delegated authority, communicate externally and cause consequential effects. Secure conventional SDLC foundations remain necessary.

## Approved architecture

- [Constitution](FRAMEWORK.md) and [threat model](framework/threat-model.md)
- [Seven domains](framework/domains.md): D1 Code & Data; D2 Identity, Authorization & Delegation; D4 Execution Environment; D5 Network & Communications; D6 Software & Agentic Supply Chain; D7 Verification & Assurance; D8 Evidence, Response & Recovery. D3 is retired as a peer and its ID remains reserved; historical mappings retain their original IDs.
- [Lifecycle](framework/lifecycle.md): iterative Plan → Design → Build → Test → Deploy → Maintain
- [Capability](framework/capability-levels.md): A0 Assist, A1 Modify, A2 Execute, A3 Act
- [Assurance](framework/assurance-levels.md): cumulative L1 Baseline, L2 Hardened, L3 High Assurance
- [Control schema](controls/control-schema.yaml): the approved record shape for future controls. Its `wave1.5-proposed` identifier names the retained schema format, not the architecture's status. [The catalog](controls/controls.yaml) remains empty and in research status.

The historical [Wave 1.5 architecture decision](research/notes/wave1.5/ARCHITECTURE-DECISION.md) and [candidate files](research/notes/wave1.5/proposed-framework/FRAMEWORK.md) document the approved architecture's origin and bounded evidence. Earlier [Wave 1 research](research/notes/wave1/README.md) and [original mappings](mappings/) preserve the initial eight-domain hypothesis. Their phase-specific status language remains historical.

During future Wave 2 work, evidence may refine control wording and mappings. Changes to the frozen architecture require an explicit architecture-change proposal and decision. The [constitution](FRAMEWORK.md#architecture-change-rule) defines this rule; see also [contribution guidance](CONTRIBUTING.md).
