# Bounded assessment experiments

Source revision: `8dbb3d66cb292b937f1c824d45258d7e5b66c632`.

[probe_validator_boundaries.py](probe_validator_boundaries.py) imports the existing synthetic test helper and catalog validator, copies records in memory, and places catalog mutants in a temporary directory. It does not fix the validators. Use the commands in [VALIDATION](../VALIDATION.md).

The L3 probe compares a valid CONFIG challenge, the same declared survivor added to global compromised functions, and compromise of an actual evidence witness. Expected security behavior is rejection of the contradictory survivor; current acceptance is AE-001. The whole workflow stays PARTIALLY SUPPORTED.

The reference probe compares the current catalog, an unknown nonempty reference, and comma-only strings in both directions. It skips historical baseline comparison solely for authoring fixtures. Current freeze verification remains enabled separately and would reject a mutated frozen catalog. Empty parsed links accepted by this authoring check are AE-002.

[probe-results.json](probe-results.json) is recorded output, not deployment evidence. These are synthetic tool-consistency tests, not proof that all frozen requirements can be satisfied while harm occurs. Proposed corrected implementations are NOT RUN.

[verify_assessment.py](verify_assessment.py) checks the delivery's provenance, links and register/handoff consistency. Passing it says nothing about runtime security or the truth of a deployment assessment.
