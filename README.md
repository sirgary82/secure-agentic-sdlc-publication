# Secure Agentic SDLC Framework

**Status:** Architecture v0.1 — FROZEN. Normative Control Catalog v0.1 — FROZEN. Framework release — NOT YET RELEASED. Human approval froze the seventeen-control Wave 2 catalog; see the [catalog freeze record](controls/CATALOG-FREEZE.md). Wave 3 composition, profile and assessment validation is authorized. Website implementation, commercial product implementation, public release and Wave 4 remain out of scope.

This vendor-neutral framework defines security and assurance conditions for software development in which AI agents can read and modify code, execute tools, use delegated authority, communicate externally and cause consequential effects. Secure conventional SDLC foundations remain necessary.

## Approved architecture

- [Constitution](FRAMEWORK.md) and [threat model](framework/threat-model.md)
- [Seven domains](framework/domains.md): D1 Code & Data; D2 Identity, Authorization & Delegation; D4 Execution Environment; D5 Network & Communications; D6 Software & Agentic Supply Chain; D7 Verification & Assurance; D8 Evidence, Response & Recovery. D3 is retired as a peer and its ID remains reserved; historical mappings retain their original IDs.
- [Lifecycle](framework/lifecycle.md): iterative Plan → Design → Build → Test → Deploy → Maintain
- [Capability](framework/capability-levels.md): A0 Assist, A1 Modify, A2 Execute, A3 Act
- [Assurance](framework/assurance-levels.md): cumulative L1 Baseline, L2 Hardened, L3 High Assurance
- [Control schema](controls/control-schema.yaml): the approved record shape for normative controls. Its `wave1.5-proposed` identifier names the retained schema format, not the architecture's status. [The normative catalog](controls/controls.yaml) has seventeen controls, including the eight preserved [golden examples](controls/golden/GOLDEN-CONTROLS.md). The schema and record status labels retain their original format semantics; catalog acceptance is recorded in the Wave 2 decision and human-approved freeze in the catalog freeze record.

The historical [Wave 1.5 architecture decision](research/notes/wave1.5/ARCHITECTURE-DECISION.md) and [candidate files](research/notes/wave1.5/proposed-framework/FRAMEWORK.md) document the approved architecture's origin and bounded evidence. Earlier [Wave 1 research](research/notes/wave1/README.md) and [original mappings](mappings/) preserve the initial eight-domain hypothesis. Their phase-specific status language remains historical.

Wave 3 tests the frozen controls without silently changing them. Control and schema defects require separate change proposals; architecture changes require an explicit architecture-change proposal and decision. The [constitution](FRAMEWORK.md#architecture-change-rule) defines this rule; see also [contribution guidance](CONTRIBUTING.md).

## Using the catalog

Start with the [human-readable controls](controls/CONTROL-CATALOG.md) and [family map](controls/CONTROL-FAMILY-MAP.md). The [dependency graph](controls/CONTROL-DEPENDENCY-GRAPH.md) explains conditional joins and protected bootstrap. The YAML defines reusable requirements, not completed observations.

Human profile decisions and deployment-specific evidence stay separate from the normative framework; see the [assessment boundary](assessment/README.md). [Derivation](research/notes/wave2/CONTROL-DERIVATION-LOG.md), [evidence](research/notes/wave2/CONTROL-EVIDENCE-REGISTER.md), [traceability](research/notes/wave2/CONTROL-TRACEABILITY.md) and the [bounded catalog review](research/notes/wave2/CONTROL-ADVERSARIAL-REVIEW.md) document the basis and limits. Wave 2 did not certify a deployment or perform the full Wave 3 cross-control attack review. Wave 3 tests composition and assessment using explicitly synthetic examples; it does not establish production conformity.
