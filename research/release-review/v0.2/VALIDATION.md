# Release validation

Fresh full candidate: **`1fed951486e9776b3f602f65ef3ba12a9e612051`**, tree **`7c2ebb45642cb9004639cb15600a84216025bb2e`**; base **`7f57d0e39e3c3336e796558d5edc14c67f35941b`**. The runner checks clean tracked/staged inputs, permits only additional review reports, captures HEAD and rejects movement before/after execution. Final review reports added afterward do not change tested code or metadata; their delta is checked separately before merge.

## Fresh checks

[results.json](validation/results.json) records exact commands, exit codes, Python 3.12.12, PyYAML 6.0.3 and jsonschema 4.26.0. All 20 release check groups meet their declared acceptance conditions:

| Subject | Result and limit |
|---|---|
| Existing regressions | PASS: 12 catalog + 21 composition + 52 assessment = 85. No tests removed, disabled or modified. |
| Freeze | PASS: 31 Phase 0 checks; frozen architecture, schema/index and all 17 control hashes preserved. |
| Release integrity | PASS: all 282 entry files unchanged except the exact 3 metadata changes; current YAML duplicate-key parsing, local reading links and nonempty actual catalog references pass. |
| Catalog/schema/reference/family checks | PASS: 17 controls, 16 families, 37 predicates, 36 evidence procedures, 135 joins. Documented skip-baseline mode is paired with independent pinned freeze verification. |
| Finite models | PASS: 6 models, 2,630 finite inputs/schedules, 9 weak-mutant witnesses. Zero complete product attacks executed. |
| Assessment replay | PASS: 30 baseline/current/adaptive records. Known AE-001/002 are not represented as fixed. |
| Generated material | PASS: catalog/families and traceability reproduce in a disposable directory/clone; graph, scenario, coverage, profile and example check modes agree. |
| Wave 3 strict checks | PASS: 12 groups, no unresolved structural/preservation errors. |
| Mapping | Current semantic/traceability assertions PASS: 17 controls, 12 TRAD, 12 ANT, 17 HVA, 9 WALK, 181 reverse edges. Raw historical scope check FAILS on enumerated authorized additions/status changes; exact exceptions and all raw errors are preserved in [mapping.json](validation/mapping.json). No unexpected error or frozen-file exception is accepted. |
| Release result binding | PASS: [tracked dirt/untracked code](validation/dirty-input-guard.json) and [actual HEAD movement in a disposable clone](validation/head-movement-guard.json) are rejected before tests. Clean counterpart is the full run above. |
| Main integration | PASS: main is an ancestor; `git merge-tree --write-tree main candidate` yields the candidate tree without conflict. Recheck at final merge gate. |
| Repository CI/review | NOT APPLICABLE at entry: 0 Actions workflows, 0 branch-protection rules, main unprotected. Normal PR merge still applies server enforcement; no admin bypass. Ruleset API reports feature unavailable for this private-repository plan. Recheck after publication. |
| Normative implementation/migration | NOT APPLICABLE: retain-current path. |
| Product runtime, certification, participant usability | NOT RUN; no such claim is made. |

## Reproduction

From a clean checkout of the exact candidate, with recorded dependencies:

```sh
PYTHONDONTWRITEBYTECODE=1 python3 research/release-review/v0.2/validate_release.py --output-dir /tmp/sasdlc-release-check
```

Use `--critical-only` for documented post-merge integrity/schema/reference/generated/model/replay checks; it omits only the three unit-test suite invocations. Full post-merge execution is permitted and recorded when run. Outputs belong outside the checkout, or in the review report directory as untracked report artifacts. The mapping checker and renderers run in a disposable clone/directory and cannot rewrite historical results.

## Finding and retest provenance

Initial full run on `cb9ad2f62bda550f62c0845fddbd30b42cc0d260` passed its checks, but a parallel adversarial run of the old runner crossed a HEAD change and mislabeled its ending revision. That run is excluded as candidate evidence. RR-03 corrected result binding in `1fed951486e9776b3f602f65ef3ba12a9e612051`; targeted rejection tests and the clean full run above supersede it. This is a release-harness correction, not an implementation of the owner's AE-001/002 work.

Prior 85-test results at `8dbb3d6` remain historical. Live official-source review is documented in [INTERPRETATION-REVIEW](INTERPRETATION-REVIEW.md); old response-byte fingerprints are not passed off as newly recomputed hashes. Another model's agreement, a signed record or a schema pass does not establish operational independence or truthful observations.

Captured renderer logs normalize trailing blank lines only; test/result content is unchanged. The final report-only delta receives fresh link/integrity checks before publication.
