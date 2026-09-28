# Validator Gap Fixes Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Reject contradictory supported L3 survivor records and empty parsed catalog references while preserving the frozen architecture, schemas and control records.

**Architecture:** Correct semantic checks in the two existing Python validators. Preserve the current assessment representation, reference syntax, public validator interfaces and historical evidence. These are tooling corrections, not a successor architecture or catalog.

**Tech Stack:** Python 3, unittest, PyYAML, jsonschema; existing repository validators and synthetic fixtures.

**Spec:** [AE-001 and AE-002 findings](../../../research/architecture-evolution/assessment/FINDINGS.md), [release decision](../../../research/architecture-evolution/decisions/RELEASE-DECISION.md), and the owner's request to plan these two fixes. The findings establish the problem; this document proposes implementation details for review.

## Baseline and fresh reproduction

Inspected and fetched on 2026-09-28. Local `main` and `origin/main` both resolve to `68f2ee97bb6e4f90c35540eb2c3a7a170d70823a`. No fix commits have been applied in preparing this plan.

The historical probe was executed against that current checkout, with output written outside the repository:

```bash
PYTHONDONTWRITEBYTECODE=1 python3 research/architecture-evolution/assessment/experiments/probe_validator_boundaries.py --root . --output /tmp/sasdlc-validator-gaps-main.json
```

Results: the valid L3 CONFIG fixture produced zero errors; adding its required survivor to global compromised functions still produced zero errors; compromising the evidence observer produced seven errors. The unchanged catalog passed; an unknown evidence reference failed; comma-only predicate/evidence references passed. The synthetic workflow remains PARTIALLY SUPPORTED: this is not a demonstrated fully supported L3 workflow bypass.

Fresh baseline regression runs also passed: 12 catalog validator tests and 52 assessment validator tests, using the exact `test_validate_catalog.py` and `test_validate_instance.py` discovery patterns below. These passing tests coexist with the reproduced gaps; they do not establish that the missing checks work. Plan links resolve, tracked files are unchanged, and `main` is the only remaining local branch.

## Global constraints

- Preserve Architecture v0.1 and Normative Control Catalog v0.1, all 17 controls and 135 dependency joins.
- Do not change `FRAMEWORK.md`, `framework/`, `controls/controls.yaml`, either schema, the catalog index, freeze manifests or golden controls.
- Preserve format identifiers and historical research/release reports. Do not replace historical failure results with corrected results.
- Do not infer empirical independence, trustworthy evidence or deployment security from a validator pass.
- Keep separate per-control fault scenarios separate. Do not union every challenge's hypothetical compromised function into one simultaneous fault model.
- Invalid references and compromised survivors must produce actionable errors, not crashes or automatic claim promotion/demotion.
- Do not weaken tests, refresh frozen hashes or add broad validation exceptions to obtain a green result.
- This task creates a plan only. Implementation, commits of fixes, push and merge are subsequent actions.

## Review focus

1. A required survivor is globally compromised, including when another listed survivor remains intact: reject the supported challenge rather than silently choosing a subset.
2. A survivor is an enforcer or observer affected by a common root compromised at the target level: apply the existing declared scope consistently, without inventing unrecorded dependency relationships.
3. Separate challenge scenarios or an explicitly unsuccessful challenge: allow honest negative evidence and avoid requiring universal simultaneous-fault tolerance.
4. Whitespace, comma-only strings and multiple blank list entries: nonempty YAML containers must not substitute for nonempty parsed references.
5. Valid padded/comma-separated references, unknown IDs and nonreciprocal links: preserve supported syntax and existing error detection.

## Files and ownership

| File | Planned responsibility |
|---|---|
| `assessment/validate_instance.py` | AE-001 supported-challenge survivor consistency checks |
| `assessment/test_validate_instance.py` | AE-001 positive, adverse and scope-boundary regressions |
| `controls/validation/validate_catalog.py` | AE-002 nonempty parsed reference checks |
| `controls/validation/test_validate_catalog.py` | AE-002 parser and authoring integration regressions |
| `research/tooling-fixes/AE-001-AE-002-VALIDATION.md` | New implementation revision, commands, results and limits; retain historical reports |
| `README.md` | After verification only, replace current manual-workaround status with a link to the correction record; retain residual limitations |

No schema, generated catalog, assessment example or normative record edit is expected. Any discovered need for one must be separately explained before implementation.

## Task 1 — Fix AE-001 in assessment validation

**Interfaces:** `validate_instance(instance, catalog=None, index=None) -> list[str]`; existing `supported_config_l3_fixture()` and `InstanceValidationTests.check_bad(instance, marker)`.

- [ ] Start a fresh `fix/validator-consistency` branch from current `main` in an isolated worktree. First verify whether either fix has landed since this plan's baseline. Preserve the untracked visualization files in the primary checkout; do not copy or delete them. Use the worktree skill when implementing.
- [ ] Add this adverse regression to `InstanceValidationTests`:

```python
def test_l3_supported_challenge_rejects_globally_compromised_survivor(self):
    x = supported_config_l3_fixture()
    ch = next(c for c in x['l3_challenges']
              if c['control_id'] == 'SASDLC-CONFIG-001')
    x['actual_scope']['compromised_functions'].append(ch['surviving_root_refs'][0])
    self.check_bad(x, 'required survivor is compromised')
```

- [ ] Run `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s assessment -p test_validate_instance.py`. The new regression must fail because its expected error is absent. Do not count unrelated errors as its success.
- [ ] Immediately after the existing `if challenge['outcome'] != 'SUPPORTED': continue`, add the bounded consistency check:

```python
compromised = set(instance['actual_scope']['compromised_functions'])
for root in instance['common_roots']:
    if root['compromised_at_target_level']:
        compromised.update(root['affected_enforcer_refs'])
        compromised.update(root['affected_observer_refs'])
for survivor in sorted(set(challenge['surviving_root_refs']) & compromised):
    errors.append(p + f': required survivor is compromised: {survivor}')
```

This joins declared facts already represented by the schema. It does not prove that an arbitrary resource label identifies a genuinely independent surviving function. Keep existing own-fault/survivor checks and observer evidence checks intact.

- [ ] Add the following scope tests. Use a fresh fixture for each subtest. Where a survivor list changes, update `test-config-l3.surviving_root_refs` to exactly match so the test isolates compromise consistency rather than existing binding checks:

| Case | Fixture mutation | Required assertion |
|---|---|---|
| Positive | No mutation | `validate_instance(...) == []` |
| Multiple survivors | Append `enf-identity-receiver` to challenge and test survivors; globally compromise original survivor | New error names original survivor |
| Common-root enforcer | Challenge/test survivor becomes `enf-identity-receiver`; first common root marks it affected and compromised at target | New error names `enf-identity-receiver` |
| Common-root observer | Challenge/test survivor becomes `obs-issuer`; first common root marks it affected and compromised at target | New error names `obs-issuer`, in addition to any existing observer rejection |
| Uncompromised common root | Same affected enforcer setup, but `compromised_at_target_level = False` | No new survivor-compromise error; valid setup stays accepted |
| Honest negative result | Globally compromise original survivor; set that challenge's outcome to `UNSUPPORTED` with a gap explaining failed survival | No new supported-survivor error; preserve overall partial workflow outcome |
| Separate fault scenarios | Retain existing multi-challenge fixture and its independent per-control fault declarations | Existing positive fixture and all four examples remain valid |

For common-root mutations, set the unused affected list to `[]` to avoid unrelated inherited faults. Assert the specific new diagnostic, not merely that some error exists. The current `target` reference group permits enforcers and observers; reuse registered IDs, not invented strings.

- [ ] Run the assessment suite again. Inspect the new diagnostic and verify that the valid CONFIG fixture still has no errors. Commit only the assessment validator and its tests as `fix: reject compromised L3 challenge survivors`.

## Task 2 — Fix AE-002 in catalog authoring validation

**Interfaces:** Preserve `split_ids(value) -> set[str]` and `validate(args) -> dict`; use `CatalogValidatorNegativeTests` temporary catalogs with `skip_baseline=True`. Frozen byte verification remains a separate gate.

- [ ] Add this regression to `CatalogValidatorNegativeTests`:

```python
def test_empty_parsed_predicate_and_evidence_links_rejected(self):
    for raw in (' ', ',', ' , ', ', ,'):
        with self.subTest(raw=raw):
            doc = self.read_yaml(ROOT / 'controls/controls.yaml')
            record = next(c for c in doc['controls']
                          if c['id'] == 'SASDLC-CONFIG-001')
            for pred in record['property']['predicates']:
                pred['evidence_refs'] = [raw]
            for evidence in record['evidence']:
                evidence['supports'] = raw
            self.write_yaml(self.catalog, doc)
            codes = {i['code'] for i in self.run_validation()['issues']}
            self.assertIn('empty_predicate_evidence_refs', codes)
            self.assertIn('empty_evidence_predicate_refs', codes)
```

CONFIG avoids an unrelated golden-record mismatch. Blank both directions to exercise the vacuous reciprocity case; a single-direction test could appear to pass solely because existing reciprocity checks reject it.

- [ ] Run `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s controls/validation -p test_validate_catalog.py`. Confirm the new diagnostic assertions fail before the fix.
- [ ] In the predicate loop, replace the duplicated parsing loop with `refs = split_ids(pred.get('evidence_refs', []))`. Immediately validate parsed cardinality:

```python
if not refs:
    issue('empty_predicate_evidence_refs',
          f'{cid}/{pid}: evidence_refs must resolve to at least one evidence ID')
```

After `supports = split_ids(ev.get('supports', []))`, add:

```python
if not supports:
    issue('empty_evidence_predicate_refs',
          f'{cid}/{eid}: supports must resolve to at least one predicate ID')
```

Preserve unknown-ID and bidirectional reciprocity checks. Preserve comma-separated syntax, trimming and set semantics. This fix rejects empty total sets; it does not introduce a new grammar forbidding every redundant separator or empty member in an otherwise valid set.

- [ ] Add boundary tests using the same temporary-catalog machinery:
  - Set all CONFIG `evidence_refs` to `[' ', ',', ' , ']` and all `supports` to `' , '`: assert both new codes.
  - Modify only one direction: assert its specific new code even when reciprocity errors also occur.
  - On unchanged CONFIG, transform each predicate's valid references into one padded comma-separated string and pad each evidence's `supports`; require no issues. The temporary catalog already bypasses historical byte comparisons, not semantic checks.
  - Keep existing unknown-reference test and add an otherwise well-formed missing reciprocal link; assert the existing `predicate_evidence_ref` / `nonreciprocal_reference` diagnostics respectively.
  - Confirm canonical 17-record catalog passes unchanged. Missing, non-string or empty-array inputs must remain rejected by shape validation; do not coerce malformed YAML into accepted records.
- [ ] Run the catalog suite and the assessment suite. Commit only the catalog validator and tests as `fix: reject empty parsed catalog reference sets`.

## Task 3 — Integrated verification and correction record

- [ ] Record the exact tested commit/tree, Python/PyYAML/jsonschema versions and output files in the new `research/tooling-fixes/AE-001-AE-002-VALIDATION.md`. Run against committed code in the isolated worktree, with logs outside the repository until deliberately added.
- [ ] Run these focused and composition checks:

```bash
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s controls/validation -p test_validate_catalog.py
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s assessment -p test_validate_instance.py
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s composition/validation -p 'test_*.py'
python3 controls/validation/validate_catalog.py --require-complete --skip-baseline --results /tmp/sasdlc-fixed-catalog.json
python3 composition/validation/verify_phase0_snapshot.py
python3 composition/validation/finite_models.py --check
python3 composition/validation/replay_assessment_redteam.py --check
python3 assessment/examples/build_examples.py --check
python3 composition/validation/validate_wave3.py --require-complete --output /tmp/sasdlc-fixed-wave3.json
PYTHONDONTWRITEBYTECODE=1 python3 research/architecture-evolution/assessment/experiments/probe_validator_boundaries.py --root . --output /tmp/sasdlc-fixed-validator-probe.json
```

Expected probe results: L3 positive still zero errors; adverse now contains the survivor-compromise diagnostic; observer boundary still rejected. Canonical catalog still passes, unknown reference still fails, empty parsed references now fail with both new codes. Keep the original stored probe results unchanged as historical evidence.

`--skip-baseline` bypasses historical authoring comparisons only. Pair it with the independent freeze verifier and explicit protected-file comparison; never present it as preservation evidence by itself.

- [ ] Compare protected paths against baseline `68f2ee97bb6e4f90c35540eb2c3a7a170d70823a`; expect no diff for `FRAMEWORK.md`, `framework/`, `controls/controls.yaml`, `controls/control-schema.yaml`, `controls/catalog-index.yaml`, `controls/catalog-freeze.yaml`, `controls/CATALOG-FREEZE.md`, `controls/golden/` and `assessment/assessment-schema.yaml`. Review the complete diff for unintended files.
- [ ] Preserve the v0.2 release harness and historical mapping gate. They pin old input hashes/scope and will legitimately report changed validator inputs after these fixes. Record such failures explicitly; do not update their frozen baselines or waive unrelated errors. Use the component checks above plus protected-file comparisons for the new correction gate. Resolve any fresh semantic/generation failure before declaring completion.
- [ ] In `README.md`, update only the current validator limitation notice after proof of both fixes, linking the correction record. Keep `docs/releases/v0.2.md`, original findings and release reviews historical. Retain the limitations around actual root independence, incomplete observations and semantic adequacy.
- [ ] Check new Markdown links and `git diff --check`. Commit the correction report and current-status clarification as `docs: record validator consistency fixes and limits`.

## Acceptance and implementation handoff

Completion requires both formerly accepted contradictions to be rejected by named errors, all positive fixtures/current records unchanged and valid, preserved observer/unknown-ID/reciprocity failures, exact frozen-byte preservation, and fresh reproducible results. A mere increase in test count is insufficient. No architecture/catalog/schema version bump or reassessment of the frozen security model is required by these changes.

Suggested execution: implement these two independently reviewable fixes sequentially in one fresh feature branch. Review the final diff for scope and diagnostic correctness before any integration. This plan authorizes no automatic push or merge.

### Deferred follow-ups

- **AE-003:** inspectable L3 scenario views; not necessary to detect an explicit survivor/global-compromise contradiction. Do not model every possible compound fault in this patch.
- **AE-005:** assessment authoring/rendering improvements; a separate usability task with its own evidence.
- **AE-006:** explanatory settlement guidance, especially that fencing future work does not prove a past unknown effect did not commit. No wording or normative change is included here.

## Local checkout housekeeping completed with this plan

Primary checkout: `${WORKSPACE}`, now on `main`. The clean older Wave 3 worktree was detached at the same commit; it was not deleted. All eight former local branches were verified as ancestors of `main` and removed with `git branch -d`. Remote branches and user files were preserved.

| Removed local branch | Preserved tip in main's history |
|---|---|
| `assessment/architecture-evolution-v0.2` | `4e9a8afb16bde0ba01d75f6e9e35051df45e4554` |
| `decision/retain-current-v0.2` | `143be8b4725f3448603d7ea88bc6609ffc0ad2ad` |
| `feat/wave2-wave3-review` | `8dbb3d66cb292b937f1c824d45258d7e5b66c632` |
| `release/v0.2` | `ffa623d35a6ffe2a0b75d28fa114b50dbf2d9e62` |
| `release/v0.2-postmerge-validation` | `0b432b568e9e3a0694364493aa7d5339ceddf664` |
| `viz-prototype` | `68f2ee97bb6e4f90c35540eb2c3a7a170d70823a` |
| `wave2-control-catalog` | `68bac1543911dcaafe782852d9f0bb1ae6857bb1` |
| `wave3-composition` | `1217dc05e801ae241b07d955f3005c154e7ea34f` |

Untracked visualization code, template, bytecode cache and `sasdlc-post-wave3-instructions/` remain untouched. The plan is a new local file; no fix was implemented and no remote state was changed.
