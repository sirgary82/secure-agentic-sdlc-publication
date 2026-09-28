# Freeze integrity

The architecture freeze is `7f57d0e39e3c3336e796558d5edc14c67f35941b`; the catalog freeze is `5258fdd43110ebb9a43c8e8e47e6bc58fb925f3c`, preserving approved source `68bac1543911dcaafe782852d9f0bb1ae6857bb1`. The catalog did not exist in main's empty catalog stub; its seventeen-record addition is approved Wave 2 work, not drift from the later catalog freeze.

## Classification

| Difference | Classification and authority |
|---|---|
| Main→catalog freeze FRAMEWORK status/change-rule text | RELEASE_STATUS_METADATA and NON_SEMANTIC_EDITORIAL_CHANGE, already authorized by catalog-freeze adoption. Current FRAMEWORK is byte-pinned to that Phase 0 snapshot and remains unchanged here. |
| Main→feature human catalog/family/dependency/composition views | GENERATED_VIEW_ONLY where produced from authoritative records; source normative additions match the approved catalog. |
| Release README/CONTRIBUTING status and docs navigation | RELEASE_STATUS_METADATA, exactly enumerated in [release-metadata.json](release-metadata.json). Only these three pre-existing paths may differ from entry. |
| Release notes/review records | NON_SEMANTIC_EDITORIAL_CHANGE: added evidence/status documents; cannot amend applicability, controls or schemas. |
| Unapproved normative differences | None permitted. Any mismatch of frozen files/records or other pre-existing input fails the release checker. |

Canonical domain, lifecycle, capability and assurance definitions retain all frozen bytes. D3 stays reserved; D4–D8 are not renumbered. All 17 record hashes, control schema, approved index, family/catalog views and historical Golden Controls are preserved. Assessment schema and validator code are unchanged; no known-fix implementation is smuggled into this release.

## Historical validators and exact exceptions

Wave 3's Phase 0 checker and strict validator run unchanged, including FRAMEWORK and manifest hashes. Catalog validation uses its documented `--skip-baseline` option to avoid prefreeze status comparisons, paired with those independent freeze checks. This is the existing reproduction procedure, not a new weakened assertion.

The mapping checker pins the pre-mapping tree and permits only its original documentation output paths. On a later complete release tree its historical scope rejects the added assessment/decision/review files and authorized README/CONTRIBUTING status changes. Preserve its code and original results. The release check executes it in a disposable clone, records every raw error, permits only the explicitly enumerated scope/status exceptions, verifies exact three-file before/after hashes, and independently checks all local mapping links/control-row joins. Any different error blocks the check. No frozen-input exception is allowed.

The earlier assessment's all-input checker is a historical assessment-stage scope check: README/CONTRIBUTING/docs navigation changed under this later explicit release authorization. Its historical pass remains attached to `8dbb3d6`. The current release checker compares every pre-existing entry file, allowing only the reviewed three-file metadata delta. New report files are not retroactively inserted into prior input manifests.
