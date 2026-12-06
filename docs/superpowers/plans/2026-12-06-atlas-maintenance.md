# Atlas Maintenance Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Deliver the four owner-requested Atlas, setup, CI and status updates and sync main with GitHub.

**Architecture:** Retain the Python renderer and static HTML; add Chromium unittest smoke tests and a shared validation command. Use GitHub Actions for the same checks.

**Tech Stack:** Python 3.12, PyYAML, jsonschema, unittest, Playwright Chromium, GitHub Actions.

**Spec:** `docs/superpowers/specs/2026-12-06-atlas-maintenance-design.md`

## Global Constraints

- Keep frozen framework, schemas, catalog, dependency index and historical research evidence byte-for-byte unchanged.
- Preserve existing untracked files.
- Keep repository v0.2, Architecture v0.1 and Catalog v0.1; no new release or tag.
- Use Python 3.12 and pinned dependencies; browser dependencies are separate.
- GitHub CI uses read-only repository permissions and full git history.

## Review Focus

- Filter excludes a saved scenario: list, selection and story must agree.
- Filter retains the selection: do not unnecessarily change the story.
- No matching scenarios: display an empty state without throwing.
- Fresh checkout: provenance checks must have complete git history.
- Current versus historical versions: clarify reading entry points without rewriting frozen or research evidence.

### Task 1: Regression tests and scenario filter

**Files:** `tests/browser/test_atlas_browser.py`, `controls/validation/explorer.template.html`.
**Interfaces:** Tests render Atlas through `render_graph.render`; browser loads the generated HTML. Template uses the existing `sstate`, `renderScList` and `selectScenario` functions.

- [ ] Add Chromium tests for excluded and retained selections, empty matches, saved scenario restoration and profile/custom navigation.
- [ ] Run `python3 -m unittest discover -s tests/browser -p 'test_*.py'`; observe filter failures before changing the template.
- [ ] Reconcile selection against matching scenarios, clear the story for empty matches and handle null selection without storing an invalid ID.
- [ ] Repeat the browser tests and existing renderer tests; expect all pass. Commit.

### Task 2: Dependencies, shared validation and CI

**Files:** `requirements.txt`, `requirements-dev.txt`, `scripts/check.py`, `.github/workflows/validate.yml`, `.gitignore`.
**Interfaces:** `python scripts/check.py` runs all existing component checks and generates Atlas outside tracked sources. CI invokes it and Task 1 browser tests.

- [ ] Pin runtime and browser dependencies with transitive dependencies; install them in a fresh virtual environment and run `pip check`.
- [ ] Add a validation entry point that fails on a failed child check and saves diagnostic logs in a temporary directory.
- [ ] Add push/PR/manual CI with full history, Python 3.12 and Chromium; use pinned action revisions and read-only permissions.
- [ ] Ignore Python/venv/validation scratch outputs without deleting existing local files.
- [ ] Run `python scripts/check.py` and browser tests in the fresh environment; expect all checks pass. Commit.

### Task 3: Setup and version documentation

**Files:** `README.md`, `docs/README.md`, `docs/explanatory/README.md`, `site/README.md`, `docs/DEVELOPMENT.md`.
**Interfaces:** Document the exact Task 2 installation/check commands and renderer/localhost preview commands.

- [ ] Add setup, verification, Atlas generation/viewing and browser-test instructions; explain historical hash-pinned harness limits.
- [ ] Add prominent version distinction and link current context from reader entry points; retain dated provenance and frozen files.
- [ ] Explain the instruction pack's mapping task is already complete and leave it untracked.
- [ ] Execute documented setup/check commands and check links, version claims and whitespace. Commit.

### Task 4: Review, verify and synchronize

**Files:** Entire branch diff only; no new product scope.
**Interfaces:** GitHub pull request targets `main`; CI and local commands validate the same tree.

- [ ] Verify frozen-file hashes and original untracked-file hashes; run all checks and browser tests.
- [ ] Obtain one fresh whole-branch review and fix any merge blockers with regression coverage.
- [ ] Push, create a PR, wait for CI and merge only after passing checks.
- [ ] Fast-forward local main and verify exact local/remote commit equality and preserved local files.
