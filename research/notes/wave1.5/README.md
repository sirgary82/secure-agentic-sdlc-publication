# Wave 1.5 architecture decision pass

**Result:** A–F and the bounded [architecture decision](ARCHITECTURE-DECISION.md) recommend readiness for human v0.1 architecture freeze review. Seven framework/schema candidates and a conditional Wave 2 plan are provided below. They are proposals: canonical adoption, control-catalog drafting and Wave 2 are not authorized by this result. Product runtime validation remains unperformed.

## Reports and decision artifacts

| Artifact | Completed architectural work |
|---|---|
| [A — Authority](A-authority-model.md) | Grant attenuation, typed authority graph, shared budgets, current reach and revocation/termination semantics. |
| [B — Acceptance](B-acceptance-independence.md) | Material predicates, independent authority/criteria/observations, bounded automation and binding through use. |
| [C — Execution boundary](C-effective-execution-boundary.md) | Complete-path assessment scope, composed external limits, consumer inventory and coverage obligations. |
| [D — Assurance profiles](D-assurance-profiles.md) | Three worked L1–L3 profiles and separate property/enforcement/evidence representation. |
| [Schema fragment](control-schema-fragment.yaml) | JSON Schema Draft 2020-12 in YAML; shape requirements and empty example collection. |
| [E — Taxonomy comparison](E-taxonomy-bakeoff.md) | Seven versus amended eight domains, decision ownership and complete D3 redistribution. |
| [F — Adversarial validation](F-adversarial-validation.md) | Five manual attack traces and executed synthetic transition checks, with explicit limits. |
| [Architecture decision](ARCHITECTURE-DECISION.md) | Thirteen-part freeze recommendation, integration rules and older Q1–Q8 disposition. |
| [Wave 2 plan](WAVE2-PLAN.md) | Future drafting sequence, inherited-family traceability, review and exit gates; separate adoption and authorization required. |

## Human-review candidates

These seven files are separate from the canonical framework. The proposed schema is a byte-identical copy of the validated fragment; its example controls array remains empty.

- [FRAMEWORK.md](proposed-framework/FRAMEWORK.md)
- [Domains](proposed-framework/framework/domains.md)
- [Lifecycle](proposed-framework/framework/lifecycle.md)
- [Capability levels](proposed-framework/framework/capability-levels.md)
- [Assurance levels](proposed-framework/framework/assurance-levels.md)
- [Threat model](proposed-framework/framework/threat-model.md)
- [Control schema](proposed-framework/controls/control-schema.yaml)

## Method, scope and input protection

The baseline is commit `7407491`, with **62 protected files** recorded in [INPUT-MANIFEST.json](INPUT-MANIFEST.json). Preserve canonical files, original reports, evidence pack, source register and mappings. All eight constitutional principles remain intact. The coordinator's earlier reading/review and comparison of the 37 requested inputs remain applicable; A–F use those reports and current architecture as evidence and proposals, not immutable decisions.

The evidence cutoff remains **2026-09-26 UTC**; analysis is dated 2026-09-27. This pass uses worked examples, manual adversarial traces, a finite synthetic model and schema shape checks. No broad new research or source census was performed. Original conflicting interpretations remain in their original files.

The bounded freeze criterion requires owned major properties, representable authority and indirect/delayed effects, clear enforcement/evidence obligations, materially differentiated assurance and no unresolved structural gap in the composed challenge. The user's authorized criterion supersedes the earlier plan's runtime-fixture prerequisite for architecture readiness. Those runtime fixtures remain unperformed; source-dependent exact mappings and advanced effectiveness claims remain qualified or withheld. Human architecture adoption and separate Wave 2 authorization are still necessary.

## Reproduce validation

**Completion check, 2026-09-27:** the artifact audit passed with all 62 protected inputs unchanged, 15 Markdown files checked, 143 local links resolved and no missing outputs, unregistered references or out-of-scope changes. The proposed schema matches the validated fragment byte for byte. The synthetic model rerun matched its recorded results exactly. These checks establish artifact integrity and the stated bounded results.

Run from the repository root. The scripts use Python 3; schema checks also require PyYAML and jsonschema. The final artifact audit is the completion check for protected hashes, output completeness/scope, links and registered references; its success must come from the actual command result.

```bash
python3 research/notes/wave1.5/validation/audit_artifacts.py
python3 research/notes/wave1.5/validation/schema_shape_check.py
python3 research/notes/wave1.5/validation/schema_shape_check.py research/notes/wave1.5/proposed-framework/controls/control-schema.yaml
python3 research/notes/wave1.5/validation/composition_model.py --output /tmp/wave15-composition-model-results.json
```

The [schema checker](validation/schema_shape_check.py) accepts an optional schema path and writes synthetic fixtures/results under `/tmp`. It accepts two valid shapes and rejects fourteen invalid shapes; this establishes no semantic evidence sufficiency, ownership or applicability. The [composition model](validation/composition_model.py) reproduces [recorded results](validation/composition_model_results.json): eleven paired families, six race interleavings per design and three additional positive controls. The inadequate race violates its limit in four schedules.

Negative cases include working permitted controls; model outcomes establish only encoded transitions. Protected atomic primitives, authentic receiver identity and durable history are assumptions. **Zero product runtime tests** were performed. Real route coverage, race resistance, revocation latency, operator independence, provider behavior and semantic effectiveness require later deployment evidence. The [audit script](validation/audit_artifacts.py) verifies repository artifacts and input protection, not those security claims.
