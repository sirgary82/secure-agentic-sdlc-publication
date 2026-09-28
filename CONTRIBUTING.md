# Contributing to the Secure Agentic SDLC Framework

**Repository version: v0.2.** Architecture v0.1 — FROZEN. Normative Control Catalog v0.1 — FROZEN. See the [release notes](docs/releases/v0.2.md) and historical [catalog freeze record](controls/CATALOG-FREEZE.md).

This repository is evidence-led. Proposed control additions or revisions should identify a security property and scoped claim, its enforcement boundary, and evidence that could verify it. Use the [canonical constitution](FRAMEWORK.md) and [control schema](controls/control-schema.yaml). Do not treat schema shape or a written control as proof of operational effectiveness.

Use primary sources where practical. Keep vendor examples as implementation evidence, not universal requirements. Clearly label inference. Avoid copying source wording when a generalized control can be stated independently.

During Wave 3, preserve the frozen controls and schema. Record proposed control/schema corrections separately under `research/change-proposals/`; do not merge them without explicit human approval. Changes to the frozen architecture require an explicit architecture-change proposal and decision under the [constitution](FRAMEWORK.md#architecture-change-rule). Open questions and contradictions remain useful inputs to that process. Preserve accepted IDs, golden examples and research history. Record source facts, framework inference and normative decisions separately. A new property requires a granularity decision and adversarial review; a new vendor example does not by itself justify a new control.
