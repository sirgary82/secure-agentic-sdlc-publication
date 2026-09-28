# Retain-current and release-scope decision

**RELEASE_DECISION_READY — KEEP_CURRENT**

Prepare repository release **v0.2** while retaining **Architecture v0.1** and **Normative Control Catalog v0.1**. This records the owner's direction; it does not approve a merge or publish a release. No additional architecture-adoption vote is needed to preserve the accepted baseline.

## Baseline and provenance

- Repository: https://github.com/sirgary82/secure-agentic-sdlc.
- Current content candidate: `assessment/architecture-evolution-v0.2` at `4e9a8afb16bde0ba01d75f6e9e35051df45e4554`; tree `7e068a44cba4542792909145244c1ead2f63789b`.
- Fetched `main`: `7f57d0e39e3c3336e796558d5edc14c67f35941b`; feature `feat/wave2-wave3-review`: `8dbb3d66cb292b937f1c824d45258d7e5b66c632`.
- Architecture freeze: `7f57d0e39e3c3336e796558d5edc14c67f35941b`. Catalog freeze: `5258fdd43110ebb9a43c8e8e47e6bc58fb925f3c`, adopting approved source `68bac1543911dcaafe782852d9f0bb1ae6857bb1`.
- Assessment delivery: `4e9a8af`, analyzing `8dbb3d6`; [assessment handoff](../assessment/HANDOFF.json) and [recommendation](../assessment/RECOMMENDATION.md) conclude KEEP_CURRENT. Only the 28 assessment artifacts were added afterward; no intervening normative or tooling change exists in this candidate.

Prior architecture/catalog approvals are recorded in [FRAMEWORK](../../../FRAMEWORK.md) and the [catalog freeze](../../../controls/CATALOG-FREEZE.md). Wave 2 and Wave 3 completion are recorded in their [catalog decision](../../notes/wave2/WAVE2-DECISION.md) and [validation decision](../../notes/wave3/WAVE3-DECISION.md). The interpretation/adoption reading layer is completed by [MAPPING_COMPLETE](../../notes/post-wave3-mapping/DECISION.md), committed in `8dbb3d6`; it is guidance, not deployment adoption evidence.

The assessment supplies technical evidence. The owner's current instruction supplies the direction to retain the baseline and prepare this release gate. Its narrower scope supersedes historical DEVELOP_PROPOSAL recommendations as work instructions, while leaving those reports intact. No changed normative semantics are adopted, so no architecture-change proposal is needed.

The other local Wave 2 branch is already an ancestor of the candidate, with zero missing commits. Its unrelated checkout files remain untouched. The original feature branch does not contain the local assessment or this decision; Stage 3 must use the decision branch or a successor containing both.

## Component versions

| Component | Retained or intended value |
|---|---|
| Repository/framework release | **v0.2**, intended; currently NOT_YET_RELEASED |
| Architecture | **v0.1 — FROZEN** |
| Normative Control Catalog | **v0.1 — FROZEN** |
| Normative control schema | `wave1.5-proposed` |
| Dependency index format | `wave2-index-1` |
| Assessment schema | `wave3-assessment-instance-1` |

No existing tags, GitHub releases or package/VERSION convention were found. Choose **v0.2** using the repository's existing `v0.1` documentation style; no conflicting label or unresolved version choice exists. Repository v0.2 does not imply Architecture v0.2. Retain historical `proposed` record/format labels and the assessment schema's draft title; no format migration or bulk version replacement is authorized here.

## Included scope and deferrals

The candidate includes the 17-control Wave 2 catalog, all 16 family mappings, 135 conditional joins and derivation/evidence material; Wave 3 composition, attacks, profiles, assessment model and validation artifacts; Traditional/Secure SDLC and Anthropic mappings; Human-vs-Agent comparison, reverse index, walkthrough, selection/adoption guidance and source provenance; and the completed architecture assessment. The three files in this decision commit join that scope for Stage 3. Earlier research remains provenance.

**Separately owned tooling:** AE-001 (L3 survivor consistency) and AE-002 (empty parsed authoring references) are being handled by the owner. No completed fix commit was identified in the inspected refs, and neither fix is included or claimed complete. Stage 3 must identify actual fix commits before including them and validate their impact. If absent, preserve the disclosed draft-tool limitations and manual checks; do not claim the current validators establish those properties. This task creates no fix proposal or implementation plan.

**Deferred:** optional L3 scenario views, typed joins/format changes, authoring improvements, settlement guidance and deployment/usability studies. They are outside this bounded release decision and are not prerequisites for retaining v0.1. No new research or improvement program is commissioned.

Evidence remains bounded framework/research validation: no deployment certification, broad product-runtime proof or empirical usability claim. Unknown deployment facts remain unknown; a release label does not strengthen assurance.

## Stage 3 release gate

1. Pin the final candidate/tree and current main, including this local decision and any explicitly identified owner fixes. Review all included changes and unresolved tooling limitations.
2. Verify the retained hashes, 17 control records, schemas and index; separate tooling changes from normative semantics. Escalate any actual normative conflict without silently merging it.
3. Prepare release status in existing unfrozen **README.md** and the status line of **CONTRIBUTING.md**; use **docs/README.md** for current navigation. Preserve governance wording. There is no existing package version or VERSION file to update. Treat byte-pinned **FRAMEWORK.md**, **framework/**, catalog freeze records and historical decisions as baseline records; do not edit them merely to advertise v0.2. Current release notes/status should explain their historical status text.
4. Run fresh appropriate tests, regression checks, hash/link/reference and generated-view checks on the exact final candidate; historical green results are not its merge gate. Record review and results under intended Stage 3 root `research/release-gates/v0.2/`.
5. Apply the owner's Stage 3 merge/release authorization and review gate, merge only after it passes, and revalidate the resulting main tree. Tagging/publication requires its own applicable authorization; none is performed here.

No substantive release choice or required input remains unresolved for this decision. Final candidate assembly, metadata edits, fresh validation and the merge gate remain Stage 3 work. Delivery branch: `decision/retain-current-v0.2`, worktree `${WORKTREE}`. [RELEASE-HANDOFF.json](RELEASE-HANDOFF.json) is the Stage 3 input; the delivery commit is reported separately, avoiding a self-referential hash.
