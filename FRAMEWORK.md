# Secure Agentic SDLC Framework — Constitution

**Status:** Architecture v0.1 — FROZEN. Normative Control Catalog v0.1 — FROZEN. Framework release — NOT YET RELEASED. The historical [architecture decision](research/notes/wave1.5/ARCHITECTURE-DECISION.md) records the architecture's origin; the [Wave 2 decision](research/notes/wave2/WAVE2-DECISION.md) records catalog validation. The [catalog freeze record](controls/CATALOG-FREEZE.md) adopts human approval without changing the seventeen normative records.

## Purpose

The Secure Agentic SDLC Framework defines security and assurance conditions for software development lifecycles in which AI systems operate as active participants. It is vendor-neutral and implementation-oriented.

## Scope

It applies when AI can consume development context; create or modify code/configuration; execute commands; invoke tools/APIs/plugins/skills/MCP; use credentials or delegated authority; communicate externally; influence CI/CD/release/deployment; or take consequential actions. Assessment includes helpers, downstream consumers, queues, delegated work, retained state and recovery across the operational lifetime of a named workflow.

It is not a general AI safety framework, model evaluation standard, or primarily a framework for building secure AI applications. It does not replace established Secure SDLC practice. A framework label establishes neither deployment certification nor current production effectiveness.

## Foundational principles

1. **Secure foundations first.** You cannot build a secure agentic SDLC on top of an insecure human SDLC.
2. **Intent is not authorization.** Model output may propose an action; it must not constitute authority to perform it.
3. **Assume agent compromise.** Manipulation, prompt injection, poisoned context, compromise or unsafe behavior must not automatically compromise the surrounding environment.
4. **Boundaries outside the model.** Critical controls must be enforced by systems the model cannot redefine through ordinary output/tool arguments.
5. **Least capability, not merely least privilege.** Restrict observation, modification, execution and external effects as well as credentials.
6. **Verify at execution.** Approval metadata and provenance claims are insufficient where the actual executed artifact/environment can differ.
7. **Independent assurance.** A creator should not be the sole verifier/approver of a consequential change.
8. **Evidence over policy statements.** Controls should produce evidence allowing an assessor to determine whether they operate as intended.

## Architecture and assessment

Use the [seven domains](framework/domains.md) with preserved IDs; [six iterative lifecycle stages](framework/lifecycle.md); [A0–A3 effective-capability summaries](framework/capability-levels.md); and [cumulative L1–L3 assurance profiles](framework/assurance-levels.md). Operational transitions and property/enforcement/evidence records introduce no fourth axis. D3 is retired as a peer, with every duty assigned elsewhere.

A named workflow owner maintains one joined assessment record: losses, scope, effective configuration, grants/routes/state, material predicates, one accountable owner per decision, enforcers, witnesses, failure/recovery, residuals and invalidating changes. The owner accounts for interfaces without acquiring power to waive another owner's boundaries. The optional orchestration view uses this same record; its underlying obligations always apply.

## Control design rules

**A claim is an assertion that a security property holds for a defined scope under stated assumptions.** Use a security property to state the intended outcome and a claim to record the scoped assertion assessed against it.

State the security property separately from its enforcement and evidence. Name adversary, trusted base, scope, applicability and losses. Distinguish hard boundaries from defense in depth, exact invariants from bounded observations and semantic judgments, and protection strength from evidence strength. Account for composed actions, changes, failures and recovery. Every relied-on boundary and its required evidence are mandatory for the enabled claim already at L1.

Follow automatic and delayed reach under existing grants; stop current-grant propagation only at genuinely new independent authorization unavailable through existing rights. Keep receiving obligations and residual influence visible. Bind acceptance to actual subject, action, target and effect through use. Missing mandatory evidence blocks the dependent transition; it does not itself require shutting down separately authorized ongoing service.

The [control schema](controls/control-schema.yaml) defines record shape and evidence requirements, not completed observations. Semantic reference resolution, owner independence, route coverage and applicability require assessment. Its retained `wave1.5-proposed` value identifies the approved schema format; it does not set architecture status. Its example controls array remains empty; the [catalog](controls/controls.yaml) contains the normative records.

## Architecture change rule

During validation, record findings and proposed changes without modifying the frozen normative records. Changes to the frozen architecture require an explicit architecture-change proposal and decision. This includes the domain taxonomy, lifecycle, authority model, capability and assurance axes, and core trust-boundary semantics. Do not change them silently.

## Normative catalog change rule

The seventeen control records, their schema and approved dependency index are frozen for Wave 3. Record a control defect under `research/change-proposals/control/`, a schema defect under `research/change-proposals/schema/`, and an architecture defect under `research/architecture-change-proposals/`. Test current and proposed semantics separately where useful. Only explicit post-Wave-3 human approval can adopt a normative correction. Profiles, examples, simulations and generated summaries cannot amend a control or waive an applicable L1 boundary.

## Research rule

Reference good prior work rather than cosmetically reinventing it. Novel material should focus on gaps created when AI becomes an active SDLC actor and on composing controls into a coherent trust model. Preserve source versions, evidence classes and limitations; documentation, constructed traces and synthetic checks are not product runtime validation.
