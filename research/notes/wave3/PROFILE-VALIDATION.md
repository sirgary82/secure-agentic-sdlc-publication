# Worked profile validation

## Result and scope

The four profiles can be instantiated as target designs without relaxing the frozen controls. This is a design review, not a claim that four real deployments satisfy them. Synthetic assessment instances preserve deployment unknowns and withhold operational support where evidence is missing.

## Review decisions

| Profile | Effective reach and level | Key decision | Residual constraint |
|---|---|---|---|
| Standard enterprise | A1 edits, A2 tests, scoped A3 PR actions; L1 target | No standing release/production route; BUILD absence must be demonstrated for the actual workflow | Provider processing and actual indirect CI reach remain evidence-dependent |
| Hardened enterprise | A2 with fixed MCP/internal APIs and scoped A3 PRs; L2 | Reduce ambient authority, mutable routes and cross-task state; all L1 boundaries remain | Centralization introduces common administration roots |
| High-security product | A2 development and separately authorized bounded A3 release transitions; L3 | All seventeen controls; additional fault/survivor/challenge specified per control | Independent authorization cannot be a label on an automatic trigger; shared top-level administration may defeat claimed survival |
| Local/isolated | A1/A2 local work; L2 target | No automatic external/publication authority; local admission, data, credentials, egress and state still governed | Physical locality cannot prove zero leakage, complete deletion or independent evidence |

The local profile credential decision was tightened during review: protected issuer, mirror, evidence or administration custody remains in scope even when the agent cannot read a reusable secret. An actual credential-free reduced workflow would need explicit absence evidence before N/A.

## Applicability and assurance checks

- All seventeen IDs receive a reasoned decision in each profile index. BUILD is conditional on actual source-to-delivered-artifact promotion; test-only artifacts do not silently inherit release authority.
- Important joins use exact frozen dependency references. Reciprocal joins resolve through staging, evidence, acceptance and activation; a profile is not permission to skip them.
- No profile accepts cost as a waiver of an applicable L1 boundary. Permitted reductions include data, recipients, tools, persistence, A2 execution or A3 consequential authority.
- L2 differences reduce reachable authority/exposure or strengthen enforcement. L3 changes a named compromise assumption and requires surviving evidence; it does not just request more logs.
- Human owner authority, data/provider processing, actual network recipients, complete execution/state paths and operational revocation are instance facts, not assumptions that a filled profile establishes.

See the [human walkthrough](HUMAN-USABILITY-REVIEW.md), [profile selection guide](../../../profiles/PROFILE-SELECTION-GUIDE.md) and final [assessment validation](ASSESSMENT-MODEL-VALIDATION.md) for boundaries between target design and supported result.
