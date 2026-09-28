# Assessment validation

Date: 2026-09-28. Analyzed source: `8dbb3d66cb292b937f1c824d45258d7e5b66c632`; tree `bdebec22592e024ae055b3724f26e858f4718f6a`. Fresh execution below is distinct from the historical Wave 3 results. Tests ran against these unchanged source bytes; only new assessment outputs were authored.

## Environment and safety

Python **3.12.12**, PyYAML **6.0.3**, jsonschema **4.26.0**. [Command log](logs/checks.json) records interpreter build and exact arguments. Scripts were inspected before execution. `PYTHONDONTWRITEBYTECODE=1` avoided cache writes; catalog mutation fixtures and the mapping replay used disposable directories. No live product was attacked, network configuration changed or remote state written. `git fetch origin` refreshed read-only remote provenance, and both refs still matched BASELINE at final recheck.

Canonical tools and historical generated results were not rewritten. The mapping validator writes its own historical result and enforces a documentation-only output scope, so it was run in a disposable local clone checked out at the exact source revision. Its old output-scope rule is **NOT APPLICABLE** to newly authorized architecture-assessment files; no exception was inserted into that tool.

## Fresh execution results

| Test | Result | Evidence / meaning |
|---|---|---|
| Catalog unit tests | PASS — 12 | [check-01](logs/check-01.log) |
| Composition unit tests | PASS — 21 | [check-02](logs/check-02.log) |
| Assessment unit tests | PASS — 52 | [check-03](logs/check-03.log); existing regressions do not cover the two new probes |
| Catalog semantic validation | PASS — 17 controls, 37 predicates, 36 evidence records, 135 joins | [catalog result](logs/catalog.json); `--skip-baseline` avoids prefreeze status comparison, with independent freeze checks below |
| Exact Phase 0 snapshot | PASS — 31 checks | [check-05](logs/check-05.log): 12 files, 17 records and two additional metadata/snapshot checks |
| Finite model regeneration | PASS — 6 models, 2,630 inputs/schedules, 9 weak-mutant witnesses | [check-06](logs/check-06.log); zero complete product scenarios executed |
| Historical assessment replay | PASS — 30 records | [check-07](logs/check-07.log); original/adaptive rejections and counterparts reproduced |
| Strict Wave 3 integrity/reference/generated checks | PASS — 12 groups, 0 errors/pending | [wave3 result](logs/wave3.json); all 17 controls exercised by 25 scenario records |
| Mapping replay in source clone | PASS — 710 local links, 181 reverse edges, 17 controls | [mapping result](logs/mapping.json); stored 18 source fingerprints inspected, no fresh external HTTP verification |
| Targeted L3 contradiction | FAIL safety expectation; counterexample reproduced | [probe results](experiments/probe-results.json), AE-001: adverse record accepted with 0 errors; valid record 0, compromised actual witness 7 |
| Targeted empty parsed references | FAIL authoring-integrity expectation; counterexample reproduced | Same results, AE-002: adverse temporary catalog passes; unknown-ID boundary produces 4 issues; actual catalog passes |
| New report/handoff consistency and source preservation | PASS — 251 source files unchanged, 9 findings consistent | [output checks](logs/output-checks.json), reproduced by `experiments/verify_assessment.py` |
| Proposed validator fixes or migrated formats | NOT RUN | No correction or normative migration implemented; this task prepares decisions |
| Runtime enforcement, real common-root failures, provider internals | NOT RUN | Requires separately authorized deployment evidence |
| Participant usability trial | NOT RUN | Volume and desk reasoning are not empirical user results |

The two safety expectations intentionally fail against the current implementation. The probe runner successfully records those failures; its exit code is not a “security passed” verdict. No architecture/control bypass is inferred from a draft parser/validator accepting a prohibited or inadequate record.

## Reproduction

Run from repository root using the recorded dependency versions. Output paths below are disposable; the probe changes no canonical files.

```sh
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s controls/validation -p 'test_*.py'
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s composition/validation -p 'test_*.py'
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s assessment -p 'test_*.py'
PYTHONDONTWRITEBYTECODE=1 python3 controls/validation/validate_catalog.py --require-complete --skip-baseline --results /tmp/ae-catalog.json
PYTHONDONTWRITEBYTECODE=1 python3 composition/validation/verify_phase0_snapshot.py
PYTHONDONTWRITEBYTECODE=1 python3 composition/validation/finite_models.py --check
PYTHONDONTWRITEBYTECODE=1 python3 composition/validation/replay_assessment_redteam.py --check
PYTHONDONTWRITEBYTECODE=1 python3 composition/validation/validate_wave3.py --require-complete --output /tmp/ae-wave3.json
PYTHONDONTWRITEBYTECODE=1 python3 research/architecture-evolution/assessment/experiments/probe_validator_boundaries.py --root . --output /tmp/ae-probes.json
PYTHONDONTWRITEBYTECODE=1 python3 research/architecture-evolution/assessment/experiments/verify_assessment.py --output /tmp/ae-output-checks.json
```

Mapping reproduction: create a disposable local clone, check out detached `8dbb3d66cb292b937f1c824d45258d7e5b66c632`, then run `PYTHONDONTWRITEBYTECODE=1 python3 research/notes/post-wave3-mapping/validate_mapping.py` inside it. Never run its write mode against historical reports to update this assessment.

Probe output normalizes temporary catalog filenames and sorts error lists; no timestamps are invented. Compare its L3 counts and reference statuses with the committed results. The fixture helper and validator code are included in the material input hashes; changing them changes the tested subject.

## What was reasoned about, not experimentally proved

The architecture alternatives in OPTIONS use constructed positive, adverse and boundary cases. Settlement, bootstrap and workflow fault-envelope cases were assessed against the complete existing clauses, not against real receiver, broker or CI implementations. Existing finite models offer bounded historical/reference evidence; they do not prove arbitrary distributed accounting, inventory completeness or semantic safety.

The report checker parses JSON, matches finding IDs/classifications/dispositions to the register, checks local links, checks source SHA-256 values against both disk and the analyzed Git tree, and enforces that changes stay under the authorized output root. Input hashes exclude new reports and logs. No output commit hash is treated as an assessment input or fabricated human approval.

The first report-integrity invocation found that its own linked `logs/output-checks.json` did not yet exist. It wrote that result; the subsequent check verifies the now-present artifact along with all other links. The [initial result](logs/output-checks-initial.json) is retained as a delivery-bootstrap issue, not a source or architecture defect.
