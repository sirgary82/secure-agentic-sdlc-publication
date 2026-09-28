# Wave 3 decision

**WAVE3_VALIDATION_COMPLETE**

**Recommendation: READY_FOR_FRAMEWORK_V0.1_DRAFT**

Astra's final decision is that the frozen architecture and seventeen-control catalog have survived the planned composition, profile and assessment-model validation sufficiently to prepare a framework draft. This is not a release, certification, production implementation or assertion of universal semantic safety. Wave 4 and website/commercial implementation have not begun.

## Frozen subject

- Architecture v0.1 remains frozen; seven peer domains retain D1, D2 and D4–D8. D3 remains retired/reserved.
- Normative Control Catalog v0.1 was frozen in `5258fdd43110ebb9a43c8e8e47e6bc58fb925f3c`, adopting approved source `68bac1543911dcaafe782852d9f0bb1ae6857bb1`.
- All seventeen normative records, their schema/index and architecture definitions remain unchanged. Authorized Phase 0 status metadata is separately pinned. Historical Wave 1, Wave 1.5, Wave 2, Golden Controls and source evidence are preserved.
- New assessment-layer corrections do not modify normative requirements. There are no unresolved frozen control, schema or architecture change proposals.

## Results and their scope

| Validation subject | Result | Interpretation |
|---|---|---|
| Composition model | 17 controls, 37 predicates, 135 conditional joins, 16 invariants | Reciprocal dependencies remain one strongly connected component, with staged activation/use/withdrawal semantics; not a DAG. |
| Attack program | 25 constructed end-to-end scenarios; all 24 required classes plus adverse knowledge affecting unchanged material | All seventeen controls are exercised. These are manual modeled traces, not product exploits. |
| Weakened attack outcomes | 19 IMPLEMENTATION_FAILURE; 6 ASSESSMENT_FAILURE | One primary classification per constructed mutant. No demonstrated frozen CONTROL_DEFECT, SCHEMA_DEFECT or ARCHITECTURE_DEFECT. Honest provider opacity remains EVIDENCE_LIMITATION; falsely declaring it sufficient is an assessment failure. |
| Executable models | 6 reference models; 2,630 inputs/schedules; 2,886 safe forbidden-effect evaluations; 9 positive checks; 9 weak-mutant bypass witnesses | Zero forbidden effects under the reference rules over their finite domains. Selected aspects of 21 scenario IDs are projected; zero complete W3-X scenarios were executed against products. |
| Fresh final red team | 8 assessment-tool finding groups corrected and retested (including the instruction recheck) | Paper false acceptance was possible in the new draft validator. The report preserves the failures and corrections; it does not hide them as a clean first pass. |
| Regression tests | 85 passing tests: 12 existing catalog, 21 composition, 52 assessment | These test code, references and synthetic records. The separate red-team replay covers 30 baseline/current/adaptive records. |
| Profiles | Four accepted target designs with four synthetic instances | Standard enterprise L1, hardened enterprise L2, high-security product L3, local/isolated L2. None is certified or claimed implemented. |
| Common causes | 17 shared compromise roots explicitly mapped | Different check names, accounts, models or services do not establish independence. L3 requires named challenged functions and surviving enforcement/observation roots. |

The [final red-team report](FINAL-COMPOSITION-RED-TEAM.md) explains attribution and closure. A fresh Astra reviewer reviewed the complete corpus and reproduced the original/adaptive findings. Its final verification turn ended on a usage limit; root Astra completed source review, correction verification and the final decision. No unperformed independent test is claimed.

## Why the composition is defensible within these limits

The required joins preserve identity versus authority, ancestor restrictions, sponsor-wide accounting and source observation history across grants, roots, retries and recovery. Receiver/resource-aware policy prevents host approval from authorizing another tenant. Complete execution/state paths include helpers, queues and later CI consumers. Admission and provenance do not establish safe semantics or operational authority. Acceptance binds the material predicate, actual artifact/effect and surviving evidence through use. Revocation, termination and recovery retain distinct obligations; uncertain committed effects are not refunded merely because execution was fenced.

These conclusions depend on implementing and assessing the stated boundaries. An authentic receipt for the wrong resource, an independent test of the wrong predicate or an incomplete route inventory cannot establish the broader property. Bounded semantic verification can still miss harm outside its stated coverage; the framework does not promise that all harmful behavior is absent.

## Profiles and assessment acceptance

The [selection guide](../../../profiles/PROFILE-SELECTION-GUIDE.md) follows context → losses → assets/data → effective capability → reach → threat assumptions → permitted effects → required properties → assurance → implementation. Cost can reduce actual scope, autonomy, data access, persistence or authority; it cannot waive an applicable L1 boundary.

The [assessment specification](../../../assessment/assessment-schema.yaml) separates frozen requirements, human decisions and deployment facts. It references exact controls/predicates rather than copying their normative text. Typed scope, authority, effective paths, common roots, enforcement, evidence, tests, exceptions, findings, residuals and invalidation can express the required facts. Five scoped outcomes replace a percentage score. Four instances validate while preserving unknowns; each supports only a narrow finite identity predicate at L1. Their overall target-level workflows remain partial, and the high-security example's actual L3 challenges remain unknown.

Final corrections bind catalog revision, actual enforcer version, declared compromise, owner-decision purpose and acceptance scope; bind N/A/nonactivation to actual graph-scope challenges; require relevant current fault/survivor evidence for L3; and enforce active exception expiry. An internally consistent fabricated record is still fabricated. Truth, complete discovery and owner competence require external observations and accountable judgment.

## Human and machine use

The four-profile editorial walkthrough found that architects can trace applicability, activated joins, level distinctions, deployment values and missing evidence. It was not a participant study. Keep effect lists beside capability labels, show target-versus-result and unknowns prominently, and make N/A conditions and evidence origin visible in future presentation work. The rich YAML remains the machine surface; the human catalog remains the normal reading surface.

The [machine-assessment feasibility review](../../../assessment/AGENTIC-ASSESSMENT-FEASIBILITY.md) distinguishes automatable checks, AI-assisted analysis, human judgments and external evidence. The [assessor threat model](../../../assessment/ASSESSMENT-AGENT-THREAT-MODEL.md) applies all seventeen controls to the assessor itself. Collection/testing does not grant management or production authority, and the collector cannot independently accept its own substantive findings.

## Remaining evidence limitations

- No vendor deployment, provider internals, real isolation mechanism or operational fault-injection exercise was tested.
- Real route/state discovery, receiver idempotency and revocation propagation require deployment evidence. Finite trusted labels and counters are not a distributed-systems proof.
- Hidden shared administration, provider processing/deletion, observer authenticity and actual surviving roots remain externally assessed facts.
- Human competence, permitted business losses, semantic verification adequacy and acceptable residual harm remain accountable judgments.
- Qualitative implementation burden and editorial usability conclusions need testing with real teams. No prices, security percentage or risk-to-level shortcut was introduced.

These limits prevent unsupported deployment claims; they do not leave a demonstrated unresolved architectural or normative blocker for the next framework-development stage.

## Evidence and completion gates

See [completion audit](COMPLETION-AUDIT.md), [composition validation](COMPOSITION-VALIDATION.md), [profile validation](PROFILE-VALIDATION.md), [assessment validation](ASSESSMENT-MODEL-VALIDATION.md), [strict repository results](validation/wave3-validation.json), [regressions](validation/regression-results.json), [finite results](validation/finite-model-results.json) and [red-team replay](validation/assessment-redteam-results.json). The [reproduction guide](validation/README.md) gives exact commands. Generated views, local links, references, synthetic examples and frozen hashes are checked separately from the technical decision.

## Delivery and next stage

Work is committed on isolated branch `wave3-composition`; the concurrent visualization checkout is outside this scope. The delivery comprises `composition/`, `profiles/`, new assessment artifacts, `research/notes/wave3/` and empty-proposal guidance under `research/change-proposals/`. No remote push, public release, website or commercial implementation is part of this completion.

Human review should consider this package for a framework v0.1 draft, preserving the stated evidence limits and assessment corrections. Preparing that draft is the recommended next stage, not work started here.

### Logical history

| Commit | Work |
|---|---|
| `5258fdd` | Freeze approved normative catalog status without semantic changes |
| `5d6ba33` | Composition model, invariants and common roots |
| `d34552f` | Twenty-five cross-control scenarios |
| `755a49e` | Assessment-agent feasibility and threat model |
| `4b47f59` | Worked profiles, coverage and usability review |
| `069d5ad` | Finite execution, authority and state models |
| `5352720` | Frozen-input and deterministic validation tooling |
| `544ceee` | Initial concrete synthetic assessment model |
| `3e9237d` | Correct assessment scope, fault and authority joins |
| `5748d5f` | Complete fresh red-team review and replay evidence |

The final `wave3: finalize validation decision` commit contains this decision, completion audit, strict results and the validator integration correction; its hash is reported on delivery rather than embedded recursively in itself.

### Instruction recheck

The user-requested [phase-by-phase recheck](INSTRUCTION-RECHECK.md) verified the initial work and corrected F08: absence/nonactivation scope proofs now bind retained-state, authority-edge and grant inventories as well as execution/data/network paths. Frozen normative semantics remain unchanged. The recheck is committed separately after the original final decision.
