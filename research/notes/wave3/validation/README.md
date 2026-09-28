# Reproduce Wave 3 validation

Run from the repository root with Python 3, PyYAML and jsonschema installed. Commands read the frozen catalog; tests mutate temporary fixtures.

```sh
python -m unittest discover -s controls/validation -p 'test_*.py' -v
python controls/validation/validate_catalog.py --require-complete --skip-baseline --results /tmp/wave3-catalog.json
python -m unittest discover -s composition/validation -p 'test_*.py' -v
python -m unittest discover -s assessment -p 'test_*.py' -v
python composition/validation/verify_phase0_snapshot.py
python composition/validation/finite_models.py --check
python composition/validation/extract_control_graph.py --check
python composition/attack-scenarios/render_scenarios.py --check
python composition/validation/render_coverage.py --check
python profiles/render_profile_index.py --check
python assessment/examples/build_examples.py --check
python composition/validation/replay_assessment_redteam.py --check
python composition/validation/validate_wave3.py --require-complete --output /tmp/wave3-validation.json
```

The historical catalog validator's `--skip-baseline` flag avoids comparing authorized Phase 0 metadata to prefreeze status text. Wave 3's separate snapshot and strict validator pin the approved normative files, exact Phase 0 manifest and FRAMEWORK status, and historical research; preservation is not waived.

The finite result is a deterministic generated artifact. Its domains and counts concern reference models, not products or full executions of the twenty-five constructed attack traces. Synthetic instance checks validate representation and selected consistency conditions, not observation truth or operational assurance. No live target is contacted.
