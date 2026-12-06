> Explanatory mapping. The frozen SASDLC framework and control catalog govern security requirements. These examples and relationships do not establish implementation conformance.

# Read SASDLC through familiar development work

Start with the question closest to your work:

- **I know ordinary SDLC. Where does SASDLC fit?** Read [the lifecycle mapping](SDLC-TO-SASDLC.md).
- **We use Anthropic's playbook. What must we check?** Read [the twelve-play comparison](ANTHROPIC-SDLC-TO-SASDLC.md).
- **Why do agent workflows need different controls?** Read [the human/agent comparison](HUMAN-VS-AGENT-CONTROLS.md).

Then follow [one change from intent to incident](WORKED-WALKTHROUGH.md), or find a control in the [reverse index](CONTROL-MAPPING-INDEX.md). These views explain existing requirements; they do not introduce a second catalog.

## Snapshot and authority

These mappings were prepared against repository revision `1217dc05e801ae241b07d955f3005c154e7ea34f` on `wave3-composition`, before the repository v0.2 release decision. [Baseline and hashes](../../research/notes/post-wave3-mapping/BASELINE.md) preserve that milestone's provenance.

**Current repository: v0.2. Architecture v0.1 and Normative Control Catalog v0.1 remain frozen.** See the [current repository status](../../README.md#current-status), [v0.2 scope](../releases/v0.2.md) and [subsequent validator corrections](../../research/tooling-fixes/AE-001-AE-002-VALIDATION.md). Historical “not released” wording in frozen records describes those milestones. The [Wave 3 decision](../../research/notes/wave3/WAVE3-DECISION.md) is complete within its stated synthetic-validation limits. These explanatory views do not establish deployment assurance or assert a published GitHub Release/tag.

External sources were inspected on **2026-09-28**. The [shared source register](SOURCES.md) records dates, editions, locators, limited excerpts and retrieval limits. The Academy snapshot has twelve practices plus an introduction and closing lesson. It is not a vendor assessment.

| Reading surface | What it answers |
|---|---|
| [Human-readable control catalog](../../controls/CONTROL-CATALOG.md) | What property, enforcement and evidence does a control require? |
| [Normative YAML](../../controls/controls.yaml) and [frozen schema](../../controls/control-schema.yaml) | What are the complete authoritative requirements and structured fields? |
| [Profile-selection guide](../../profiles/PROFILE-SELECTION-GUIDE.md) | What losses, scope, permitted effects and target assurance do humans choose? |
| [Assessment guide](../../assessment/ASSESSMENT-GUIDE.md) | What actual facts and evidence support each scoped result? |
| These explanatory guides | Where does familiar work connect to those requirements and decisions? |

## Lifecycle is navigation

```mermaid
flowchart LR
  Plan --> Design --> Build --> Test --> Deploy --> Maintain
  Test --> Design
  Maintain --> Plan
  Deploy --> Build
```

Arrows show recurring work, not an assurance ladder or the complete dependency graph. Security obligations apply wherever their conditions occur. Retirement, offboarding and disposal remain within Maintain. A deployment gate does not excuse missing protection during a design session that observes private source. [Canonical lifecycle](../../framework/lifecycle.md).

## Who decides, who enforces, who observes?

| Role | Decision or action | Example |
|---|---|---|
| Policy owner | Sets permitted losses, observation, effects and concrete bounds | Data owner allows Confidential source only to a named provider account/purpose |
| Enforcer | Makes the decision unavoidable on the actual path | Context gate, credential broker, loader and final resource receiver |
| Witness | Produces evidence relevant to the exact property | Receiver receipt, loaded-state observer, protected test runner |
| Acceptor | Has competent authority and a genuine veto over a material transition | Qualified release authority examines actual artifact, target and relevant evidence |
| Workflow owner | Keeps scope, routes, joins and responsibilities coherent | Platform owner maintains the agent-to-CI-to-release handoff record |

These are functions, not a mandatory organization chart. A domain owns a distinct decision; implementers may span teams. Independence is assessed for each material predicate, not inferred from different role names. A **predicate** is a specific condition to be established, such as an artifact matching an accepted digest. A **claim** is an assertion that a security property holds for a defined scope under stated assumptions. [Domain ownership](../../framework/domains.md).

## Three distinctions to retain

**Capability:** [A0 Assist, A1 Modify, A2 Execute, A3 Act](../../framework/capability-levels.md) describe effective reach, including indirect and delayed effects. Opening a PR is A3; isolated CI is A2. Neither implies production authority when production genuinely needs a new separately held grant.

**Assurance:** [L1 Baseline, L2 Hardened, L3 High Assurance](../../framework/assurance-levels.md) concern the same scoped property under stated assumptions. L1 already needs every required boundary. L2 reduces exposure, ambient authority or shared state and strengthens enforcement. L3 names additional failures and independently challenges what survives. A profile target is not a supported result.

**Property → enforcement → evidence:** preventing a wrong-tenant release is the property; unavoidable recipient checks enforce it; actual receiver decisions and negative tests provide evidence. A policy document or telemetry dashboard alone cannot do all three.

The **Effective Execution Boundary** is everything that must remain constrained for an agent-caused action to remain contained. The [normative definition](../../framework/threat-model.md#assessment-scope-and-enforced-limits) distinguishes the scope graph from externally enforced limits. Separate protected compartments can compose; merely drawing them cannot contain an effect.

## Limits and practical choices

The [four Wave 3 profiles](../../profiles/PROFILE-SELECTION-GUIDE.md#worked-starting-points) are constructed targets. Their synthetic assessment instances keep unknowns visible. Implementation effort, security importance and evidence strength are different. If a required boundary is unaffordable, narrow actual reach, data, persistence or autonomy; do not retain the same claim with weaker L1 protection.

Use the [validation record](../../research/notes/post-wave3-mapping/VALIDATION.md) for mapping checks and desk-review limits. Source refresh, complete row coverage and a valid schema establish neither production conformance nor universal semantic safety.
