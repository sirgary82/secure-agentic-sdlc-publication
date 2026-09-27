# Wave 1.5 architecture decision pass

**Scope:** resolve architecture decisions A–E, challenge them through F, and decide whether the v0.1 architecture is ready for human freeze review. This pass does not draft the control catalog or adopt changes to canonical framework files.

## Method and inputs

- Start from commit `7407491`; preserve every tracked input using [INPUT-MANIFEST.json](INPUT-MANIFEST.json).
- The coordinator's completed Wave 1 reading and review remain applicable: all 37 requested framework/report/source inputs were compared with that commit and found unchanged. Reinspect the current constitution, axes, schema and research process; use the completed reports, reconciliation, F2, synthesis, source register and prior hypotheses as evidence, not immutable decisions.
- Use worked examples, explicit adversarial traces and bounded model checks. Distinguish architectural consistency from runtime enforcement and empirical security effectiveness.
- Reuse the evidence cutoff of 2026-09-26 UTC. Any narrowly necessary new source verification must record the decision it resolves and its date/limits. No broad landscape search or citation-count target.
- Keep the eight constitutional principles unless a documented contradiction requires a proposed change. Preserve conflicting research in its original files.

## Decision sequence

1. Resolve authority/delegation, acceptance/independence and execution paths in A–C, with separate file ownership.
2. Use those results for worked assurance profiles and property/enforcement/evidence representation (D), and an equal-example taxonomy comparison (E).
3. Challenge the composed architecture with the five required end-to-end cases (F). Record defects and corrections; retain residual losses explicitly.
4. Decide architecture freeze readiness. An unresolved implementation threshold, vendor mapping or quantitative effectiveness question is not an architectural blocker by itself.
5. If ready, create seven proposed framework/schema copies and a Wave 2 drafting plan for human review. Do not modify canonical files or begin Wave 2.

## Freeze rule

The architecture is ready only if each major property has an owner; authority and indirect/delayed effects are representable; execution paths and acceptance conditions have clear enforcement and evidence obligations; assurance profiles differ materially; and adversarial examples reveal no unresolved structural gap. Otherwise identify the smallest material architectural blocker and the minimum work that resolves it.

## Validation discipline

Negative traces include an allowed positive control and a deliberately inadequate design where useful. A model accepting or rejecting an event demonstrates only its encoded semantics. Product enforcement, timing, race resistance, revocation propagation and semantic correctness require deployment-specific evidence in later work.

Completion records and artifact links will be added after A–F and the architecture decision are verified.
