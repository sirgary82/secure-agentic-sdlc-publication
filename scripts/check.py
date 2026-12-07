#!/usr/bin/env python3
"""Run current component checks without rewriting historical validation artifacts."""
from __future__ import annotations

import os
from pathlib import Path
import subprocess
import sys
import tempfile

from jsonschema import FormatChecker


ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    missing_formats = {"uri", "date-time"} - FormatChecker().checkers.keys()
    if missing_formats:
        print(f"Missing schema format providers: {', '.join(sorted(missing_formats))}. "
              "Install requirements.txt.", file=sys.stderr)
        return 1
    output = Path(tempfile.mkdtemp(prefix="sasdlc-check-"))
    checks = [
        ("privacy-provenance", ["controls/validation/history_provenance.py", "verify"]),
        ("catalog-and-atlas-tests", ["-m", "unittest", "discover", "-s", "controls/validation", "-p", "test_*.py"]),
        ("assessment-tests", ["-m", "unittest", "discover", "-s", "assessment", "-p", "test_*.py"]),
        ("composition-tests", ["-m", "unittest", "discover", "-s", "composition/validation", "-p", "test_*.py"]),
        ("catalog", ["controls/validation/validate_catalog.py", "--require-complete", "--skip-baseline", "--results", str(output / "catalog.json")]),
        ("freeze", ["composition/validation/verify_phase0_snapshot.py"]),
        ("finite-models", ["composition/validation/finite_models.py", "--check"]),
        ("examples", ["assessment/examples/build_examples.py", "--check"]),
        ("wave3", ["composition/validation/validate_wave3.py", "--require-complete", "--output", str(output / "wave3.json")]),
        ("atlas", ["controls/validation/render_graph.py", "--out-dir", str(output / "atlas")]),
    ]
    environment = {**os.environ, "PYTHONDONTWRITEBYTECODE": "1"}
    print(f"Validation logs and generated Atlas: {output}", flush=True)
    failed = []
    for name, arguments in checks:
        with (output / f"{name}.log").open("w", encoding="utf-8") as log:
            result = subprocess.run([sys.executable, *arguments], cwd=ROOT, env=environment,
                                    stdout=log, stderr=subprocess.STDOUT, check=False)
        text = (output / f"{name}.log").read_text(encoding="utf-8")
        print(f"{'FAIL' if result.returncode else 'PASS'} {name}", flush=True)
        if result.returncode:
            failed.append(name)
            print(text, flush=True)
        elif name.endswith("tests"):
            print(text.strip(), flush=True)
    if failed:
        print(f"Failed checks: {', '.join(failed)}", file=sys.stderr)
        return 1
    print("All component checks passed. Browser tests are a separate command.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
