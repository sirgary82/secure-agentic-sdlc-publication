# Release baseline

Repository: https://github.com/sirgary82/secure-agentic-sdlc. Review date: 2026-09-28. Explicit merge target: **main**, despite GitHub's current default `wave2-control-catalog`.

- Entry: local `decision/retain-current-v0.2` at `143be8b4725f3448603d7ea88bc6609ffc0ad2ad`, tree `93526b3e0b3c0d08402ab5d2d75acda93d45a16d`.
- Review branch/worktree: `release/v0.2`, `${WORKTREE}`.
- Fetched/local main and merge base: `7f57d0e39e3c3336e796558d5edc14c67f35941b`. Original remote feature: `8dbb3d66cb292b937f1c824d45258d7e5b66c632`.
- Assessment delivery: `4e9a8afb16bde0ba01d75f6e9e35051df45e4554`. [Release handoff](../../architecture-evolution/decisions/RELEASE-HANDOFF.json) records KEEP_CURRENT direction and retained hashes; decision delivery is the entry revision above.
- Architecture freeze: `7f57d0e39e3c3336e796558d5edc14c67f35941b`; catalog freeze `5258fdd43110ebb9a43c8e8e47e6bc58fb925f3c`, approved normative source `68bac1543911dcaafe782852d9f0bb1ae6857bb1`.

No intervening normative or separately completed AE-001/AE-002 fix commit is present. Wave 2 commit `68bac15` is already an ancestor, with zero missing commits. Unrelated files in the other checkout remain untouched. All assessment and decision records are included, even though the original feature branch lacks them.

Architecture implementation, successor-baseline creation and schema migration: **NOT APPLICABLE**. Repository version is **v0.2**; architecture/catalog remain **v0.1**; schema/index IDs remain `wave1.5-proposed`, `wave2-index-1`, `wave3-assessment-instance-1`.

Scope includes the full catalog, conditional joins, Wave 3 models/profiles/assessment and validation, Traditional/Secure SDLC and Anthropic mappings, Human-vs-Agent comparison, reverse index, walkthrough/adoption guidance and historical research. Optional improvements stay deferred. [Release notes](../../../docs/releases/v0.2.md) disclose both separately owned tooling gaps and bounded evidence claims.

## Repository workflow and authority

The current user prompt authorizes the review, exact non-normative corrections/status updates, normal PR publication and merge if the gate passes. It supplies retain-current direction, not a fabricated separate approval message. Frozen normative corrections would still require a distinct decision.

At entry, GitHub reports `main` unprotected, zero branch-protection rules and zero Actions workflows; no required reviewers/status checks are configured. Ruleset enumeration returned HTTP 403 explaining that the feature requires an upgraded plan or a public repository; no unavailable rule was bypassed. Normal PR merge will still be used, explicitly targeting main. No PR, tag or GitHub release existed at entry. The repository has no established tag/release-publication convention; do not create either solely because metadata uses v0.2.

This prompt's review root `research/release-review/v0.2/` supersedes the second-stage suggested `research/release-gates/v0.2/`; the historical handoff is not rewritten. Final candidate/base/PR and resulting main are recorded in the merge and post-merge reports. No missing input blocks entry; known tool limitations constrain claims as disclosed.
