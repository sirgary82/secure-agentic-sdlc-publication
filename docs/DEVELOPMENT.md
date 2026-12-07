# Development setup and validation

The supported tool environment is **Python 3.12** with Git and a full repository
history. Run the following commands from the repository root on Linux or macOS.
No Node.js build, service account or API key is required.

## Setup

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pip check
```

`requirements.txt` pins PyYAML, jsonschema and their transitive dependencies.
It also includes the URI and date-time format providers used by the existing
schemas; jsonschema alone silently skips formats whose providers are missing.
The shared check command fails early if either required format is unavailable.
The virtual environment and Python caches are ignored. If using a shallow
checkout, run `git fetch --unshallow` before provenance/integrity checks; those
checks intentionally consult historical commits.

For native Windows Atlas preview, use `py -3.12 -m venv .venv` and activate
`.venv\Scripts\Activate.ps1` in PowerShell. Use a writable temporary output
directory in place of `/tmp`. For the full validation suite on Windows, use WSL
and a Linux checkout: existing provenance tools invoke `python3`, and frozen
file hashes require the original line endings. Native Windows full-suite
validation is not a supported environment.

## Validation

```bash
python scripts/check.py
```

This command runs the catalog/Atlas, assessment and composition unittest suites,
complete catalog authoring validation, independent Phase 0 freeze verification,
finite models, generated-example checks, strict Wave 3 validation and Atlas
generation. It prints each result, returns a nonzero exit code if any check
fails, and retains logs and generated output in the temporary directory it names.
It uses the active Python environment and runs from the repository root even
when invoked by an absolute path from another working directory.

Catalog validation explicitly uses `--skip-baseline` for its historical
authoring comparison. This does **not** disable the separate Phase 0 frozen-file
and record verification or strict Wave 3 provenance checks. Historical release,
mapping and red-team replay harnesses pin old input hashes; they are not current
component gates. In particular, the corrected validator intentionally differs
from the original replay digest. Preserve historical artifacts instead of
regenerating them to make a digest pass. See the
[validator correction record](../research/tooling-fixes/AE-001-AE-002-VALIDATION.md#historical-replay-mismatch).

These checks establish structural consistency and bounded synthetic results,
not deployment security or an assurance verdict.

The [privacy history migration](PRIVACY-MIGRATION.md) preserves original evidence
IDs and resolves their sanitized counterparts explicitly. `scripts/check.py`
verifies that map and the unchanged protected hashes before component checks.
For raw Git lookups of old recorded IDs, use the resolver documented there.

## Chromium interaction tests

Install the extra, pinned test dependencies and matching browser:

```bash
python -m pip install -r requirements-dev.txt
python -m pip check
python -m playwright install chromium
python -m unittest discover -s tests/browser -p 'test_*.py' -v
```

On a Linux machine missing browser system libraries, use
`python -m playwright install --with-deps chromium`; installing system packages
may require administrator rights. CI uses Ubuntu 24.04, supported by the pinned
Playwright release; newer OS releases may need a newer browser-test dependency
set before their system dependencies can be installed. Ordinary renderer and validation use does not
require Playwright or Chromium. Browser tests generate disposable HTML, use
isolated browser contexts, block external font requests, and check filter/story
consistency, empty-result recovery, saved selections and profile/custom navigation.

## Atlas preview

Follow the [Atlas generation and localhost preview instructions](../site/README.md#generate-and-view).
Generated output belongs outside tracked source files. Template changes go in
`controls/validation/explorer.template.html`; data assembly goes in
`controls/validation/render_graph.py`.

## CI and change scope

[GitHub Actions](../.github/workflows/validate.yml) runs the same component and
Chromium commands for pull requests into `main`, pushes to `main`, and manual
runs. It checks out full history, installs the pinned dependencies on Ubuntu
24.04 with Python 3.12, and keeps validation read-only. It builds the Atlas Pages
package for every checked revision. After public launch, a separate deployment
job with scoped Pages permissions can publish successful main/tag builds; PRs
and private repositories skip deployment. See [the launch guide](PUBLIC-RELEASE.md).

Repository v0.2 is distinct from frozen Architecture v0.1 and Catalog v0.1.
Historical schema identifiers, freeze statuses and candidate validation records
remain unchanged. Use the [current README](../README.md#current-status) for
repository status; changing tools or reading views does not create a new
architecture/catalog version or a GitHub Release/tag.

The local `sasdlc-post-wave3-instructions/` pack, when present, is an earlier
mapping assignment. Its [completed mapping decision](../research/notes/post-wave3-mapping/DECISION.md)
already records that work; importing the pack is not a request to repeat it.
Keep unrelated local notes and generated caches out of commits.
