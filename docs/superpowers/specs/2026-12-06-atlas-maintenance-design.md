# Atlas maintenance and reproducible validation

Implement the owner's four requested updates: fix scenario filtering, document
Atlas setup, declare dependencies and CI, and reconcile current status wording.
Keep the frozen framework, schemas, catalog, dependency index and historical
research evidence byte-for-byte unchanged. Preserve existing untracked files.

## Approach

Keep the current Python renderer and static HTML. When an invariant filter hides
the selected scenario, select the first matching scenario; keep an existing
matching selection. Show an explicit empty state if no scenario matches. Test
the generated page in Chromium, including saved selections and tab/profile
navigation. No frontend build system or new hosting service is needed.

Use Python 3.12, pinned runtime dependencies and a separate pinned browser-test
dependency set. A documented validation script runs the three existing unittest
suites, catalog authoring checks, an independent freeze check, finite models,
generated-example checks, strict Wave 3 checks and Atlas generation. Browser
tests run separately so ordinary tool users do not need a browser installation.
CI runs both with read-only repository permissions and full git history.

Clarify that repository v0.2 contains Architecture v0.1 and Catalog v0.1. Preserve
historical snapshots and release-candidate evidence; add current-context wording
to reader entry points. Do not invent a GitHub release, tag or version bump.

## Acceptance

- The scenario list, pressed selection and displayed story agree after filtering.
- A fresh virtual environment can install the declared requirements and run the
  documented checks; Chromium tests reproduce the filter bug before its fix.
- GitHub CI executes the same checks and passes before merge.
- README links to setup/Atlas instructions and distinguishes component versions.
- Frozen files and pre-existing untracked file contents remain unchanged.
- Commit, review and merge the updates; local main must match GitHub main.
