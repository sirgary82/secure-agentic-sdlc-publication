# Secure Agentic SDLC Framework

Security and assurance conditions for software development in which AI agents can read and modify code, execute tools, use delegated authority, communicate externally and cause consequential effects.

The framework connects **threats → security properties → enforcement → evidence**. It assumes an agent may be compromised and asks which independently enforced boundaries limit the harm it can cause. Secure conventional SDLC foundations remain necessary.

## Current status

**Repository v0.2 — Wave 2 and Wave 3 complete, with subsequent validator fixes merged.**

**Version guide:** v0.2 is the repository's framework/research version. Architecture
v0.1 and Normative Control Catalog v0.1 are separately versioned, frozen
components; their v0.1 labels are intentional. Historical freeze records retain
the status at their milestone. Use `main` for the current repository view. This
version label does not assert that a GitHub Release or version tag was published.

| Component | Current state |
|---|---|
| Architecture | **v0.1 — FROZEN**; seven domains, with D3 retired/reserved |
| Normative control catalog | **v0.1 — FROZEN**; 17 controls covering 16 historical control families |
| Composition validation | **WAVE3_VALIDATION_COMPLETE** within the documented synthetic-validation scope |
| Profiles and assessment | Four worked profiles, an assessment-instance schema, synthetic examples and validation tooling |
| Architecture evolution review | **KEEP_CURRENT**; no successor architecture justified by the reviewed evidence |
| Validator corrections | **AE-001 and AE-002 fixed**; 96 regression tests passed at the correction milestone |

Repository v0.2 packages the framework and research; it does not rename the architecture or catalog to v0.2. See the [release scope](docs/releases/v0.2.md), [retain-current decision](research/architecture-evolution/decisions/RELEASE-DECISION.md), [Wave 3 decision](research/notes/wave3/WAVE3-DECISION.md) and [validator correction record](research/tooling-fixes/AE-001-AE-002-VALIDATION.md).

This work provides a framework, worked examples and bounded validation. It does not certify a deployment or establish production security. The example assessments are synthetic and their overall workflow claims remain partially supported.

## Start here

| If you want to… | Read |
|---|---|
| Understand the framework | [Explanatory guide](docs/explanatory/README.md) and [worked walkthrough](docs/explanatory/WORKED-WALKTHROUGH.md) |
| Read the security requirements | [Human-readable control catalog](controls/CONTROL-CATALOG.md) |
| Choose a workflow scope and assurance target | [Profile selection guide](profiles/PROFILE-SELECTION-GUIDE.md) |
| Assess an implementation | [Assessment guide](assessment/ASSESSMENT-GUIDE.md), [schema](assessment/assessment-schema.yaml) and [synthetic examples](assessment/examples/) |
| Understand how controls compose | [Composition invariants](composition/composition-invariants.md), [conditional dependencies](controls/CONTROL-DEPENDENCY-GRAPH.md) and [common-cause failures](composition/COMMON-CAUSE-FAILURES.md) |
| Inspect the validation evidence | [Wave 3 completion audit](research/notes/wave3/COMPLETION-AUDIT.md) and [subsequent validator corrections](research/tooling-fixes/AE-001-AE-002-VALIDATION.md) |
| Explore the framework interactively | [SASDLC Atlas setup and preview](site/README.md): framework map, dependency explorer and attack scenarios |
| Run or contribute to the tools | [Development setup and validation](docs/DEVELOPMENT.md), including dependencies and CI |

The human-readable catalog is the normal reading surface. The [normative YAML](controls/controls.yaml) and [control schema](controls/control-schema.yaml) support tooling and detailed assessment.

## Help review and improve the framework

This is the **public review repository** for Secure Agentic SDLC. It preserves
the sanitized project history and checked validation provenance. The original
repository remains private; see [repository roles and launch checks](docs/PUBLIC-RELEASE.md#repository-roles).

The project is open for public feedback. We welcome developers,
platform teams, security practitioners, researchers and first-time readers.
Contribute a question, confusing passage, synthetic counterexample, tooling bug
or experience report; a pull request is not required.

Start with [how to contribute](CONTRIBUTING.md), or open a
[feedback issue](https://github.com/sirgary82/secure-agentic-sdlc-publication/issues/new?template=feedback.yml).
Concrete feedback is especially useful on assessment authoring, L3 fault
scenarios, settlement guidance and example clarity. See [governance](GOVERNANCE.md),
[community guidelines](CODE_OF_CONDUCT.md) and [confidential reporting](SECURITY.md).

The planned [hosted Atlas](https://sirgary82.github.io/secure-agentic-sdlc-publication/) will
replace temporary artifact links once GitHub Pages is activated. Until then,
use the local preview instructions. After activation, checked main updates and
compatible version tags rebuild it automatically.
See the [Atlas guide](site/README.md) and [public-launch guide](docs/PUBLIC-RELEASE.md).

Original framework by **Ari Kouhia (@sirgary82)**. Framework/docs/structured
content: **CC BY 4.0**; software/tooling: **Apache-2.0**. Both allow commercial
use under their terms. See the [license map](LICENSE),
[attribution guidance](ATTRIBUTION.md) and [citation metadata](CITATION.cff).

## Architecture

The [constitution](FRAMEWORK.md) and [threat model](framework/threat-model.md) define the framework's scope and core security concepts.

### Seven security domains

| ID | Domain |
|---|---|
| D1 | Code & Data |
| D2 | Identity, Authorization & Delegation |
| D4 | Execution Environment |
| D5 | Network & Communications |
| D6 | Software & Agentic Supply Chain |
| D7 | Verification & Assurance |
| D8 | Evidence, Response & Recovery |

[D3 is retired/reserved](framework/domains.md); D4–D8 retain their IDs. Agent, model and tool responsibilities are assigned across these domains and workflow ownership.

- **[Lifecycle](framework/lifecycle.md):** iterative Plan → Design → Build → Test → Deploy → Maintain. These tags locate work; security obligations apply wherever their conditions occur.
- **[Effective capability](framework/capability-levels.md):** A0 Assist → A1 Modify → A2 Execute → A3 Act, including indirect and delayed effects through helpers, CI, delegated tasks and persistent state.
- **[Assurance](framework/assurance-levels.md):** L1 Baseline → L2 Hardened → L3 High Assurance. L1 already requires every boundary needed for the scoped security property. L2 strengthens protection; L3 adds explicit compromise assumptions and stronger independently challenged evidence.

The **Effective Execution Boundary** is everything that must remain constrained for an agent-caused action to remain contained. The [normative definition](framework/threat-model.md#assessment-scope-and-enforced-limits) governs its precise scope. Other core concepts include bounded authority and aggregate budgets, predicate-specific independence, approval binding through use, and distinct revocation, termination and recovery obligations.

## What has been delivered

### Controls and composition

Wave 2 delivered **17 normative controls**, **37 predicates** and **135 conditional dependency joins**. The [family map](controls/CONTROL-FAMILY-MAP.md), [control families](controls/families/) and [traceability record](research/notes/wave2/CONTROL-TRACEABILITY.md) explain their coverage and evidence. The eight [golden controls](controls/golden/GOLDEN-CONTROLS.md) remain as preserved milestone examples.

Wave 3 tested how those controls work together through **16 invariants**, **25 constructed attack scenarios**, **six executable finite models** and a review of **17 common compromise roots**. See the [attack register](research/notes/wave3/COMPOSITION-ATTACK-REGISTER.md), [composition coverage](composition/CONTROL-COMPOSITION-COVERAGE.md) and [final red team](research/notes/wave3/FINAL-COMPOSITION-RED-TEAM.md). These are modeled and synthetic checks, not claims of real product exploitation or runtime protection.

### Profiles and assessment

The worked profiles cover [standard enterprise L1](profiles/standard-enterprise-l1.md), [hardened enterprise L2](profiles/hardened-enterprise-l2.md), [high-security product L3](profiles/high-security-product-l3.md) and [local/isolated development](profiles/local-isolated-development.md).

The framework keeps three layers distinct:

1. **Normative requirements:** what must be true, where it is enforced and what evidence is required.
2. **Human profile decisions:** protected assets, unacceptable losses, permitted capability, threat assumptions and target assurance.
3. **Assessment instances:** actual systems, identities, routes, configurations, evidence, findings and residual risks.

Assessment uses scoped outcomes—SUPPORTED, PARTIALLY SUPPORTED, UNSUPPORTED, NOT APPLICABLE and UNKNOWN—rather than a compliance percentage. If a required boundary is unaffordable, narrow the workflow or withhold the security claim. See the [assessment boundary](assessment/README.md), [machine-assessment feasibility](assessment/AGENTIC-ASSESSMENT-FEASIBILITY.md) and [assessment-agent threat model](assessment/ASSESSMENT-AGENT-THREAT-MODEL.md).

### Related-work mappings

The explanatory material maps [traditional Secure SDLC](docs/explanatory/SDLC-TO-SASDLC.md), [Anthropic's AI-native SDLC](docs/explanatory/ANTHROPIC-SDLC-TO-SASDLC.md) and [human versus agent controls](docs/explanatory/HUMAN-VS-AGENT-CONTROLS.md) to the framework. A [reverse index](docs/explanatory/CONTROL-MAPPING-INDEX.md) connects those mappings to controls. These views explain the requirements; they do not amend them.

## Validation tooling and remaining limits

The assessment validator now rejects a supported L3 challenge whose required survivor is declared compromised globally or through an applicable common root. The catalog authoring validator rejects predicate/evidence references that parse to empty sets. Both corrections preserve the frozen architecture, schemas and control records.

The [correction record](research/tooling-fixes/AE-001-AE-002-VALIDATION.md) documents 96 passing regression tests, frozen-file checks and the original probes after correction. It also explains a historical replay hash mismatch: the validator changed, while all 30 replay case outcomes remained unchanged. Historical validation artifacts retain their original inputs and results.

A validator pass does not establish truthful evidence, complete route discovery, actual independence of surviving roots, provider behavior or adequate semantic verification. Those facts still require deployment-specific observations and accountable human judgment. No empirical usability study or universal semantic-safety claim is supplied.

## Next work and contributions

Follow-up opportunities include clearer L3 scenario views, assessment authoring improvements, settlement guidance and deployment/usability studies. They are separate from the two completed validator fixes; see the [architecture-evolution findings](research/architecture-evolution/assessment/FINDINGS.md).

The architecture and catalog remain frozen. Changes to normative requirements or core architecture require the explicit process in the [constitution](FRAMEWORK.md#architecture-change-rule) and [contribution guidance](CONTRIBUTING.md). Profiles, tools and explanatory views cannot waive an applicable L1 boundary.

Earlier [Wave 1 research](research/notes/wave1/README.md), the [Wave 1.5 architecture decision](research/notes/wave1.5/ARCHITECTURE-DECISION.md), [catalog freeze record](controls/CATALOG-FREEZE.md) and [v0.2 release notes](docs/releases/v0.2.md) preserve milestone provenance, including the original eight-domain hypothesis and superseded tooling limitations. Their status text describes those milestones. Retained schema identifiers such as `wave1.5-proposed` identify formats, not the current approval status.
