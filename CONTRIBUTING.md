# Contributing to the Secure Agentic SDLC Framework

**Repository version: v0.2.** Architecture v0.1 — FROZEN. Normative Control Catalog v0.1 — FROZEN. See the [release notes](docs/releases/v0.2.md) and historical [catalog freeze record](controls/CATALOG-FREEZE.md).

## Start with feedback

You do not need to be an expert or submit code to contribute. We welcome reports
from developers, security reviewers, platform teams, researchers and first-time
readers. Tell us where you got stuck, which assumption does not fit your work,
or what a concrete example helped you understand.

- [Feedback or question](https://github.com/sirgary82/secure-agentic-sdlc-publication/issues/new?template=feedback.yml): reading experience, terminology, missing examples and adoption questions.
- [Framework finding](https://github.com/sirgary82/secure-agentic-sdlc-publication/issues/new?template=framework-finding.yml): a specific claim, control, dependency or counterexample that needs review.
- [Tooling bug](https://github.com/sirgary82/secure-agentic-sdlc-publication/issues/new?template=tooling-bug.yml): Atlas, validators, setup or CI problems.

Search existing issues first when practical. One topic per issue helps discussion.
Uncertain findings are welcome; distinguish what you observed from what you infer.
Do not post credentials, customer material or exploitable vulnerability details.
Use the [security policy](SECURITY.md) for confidential reports.

## Useful first contributions

- Explain an unclear term or repair a broken link.
- Walk through a profile and describe a missing step.
- Reproduce a setup or Atlas problem with sanitized inputs.
- Add a small regression for a demonstrated tooling bug.
- Propose a synthetic example with its assumptions and limitations stated.

The [development guide](docs/DEVELOPMENT.md) explains setup and checks. The
[Atlas guide](site/README.md) provides the interactive reading entry point.
Follow the [community guidelines](CODE_OF_CONDUCT.md) in issues and reviews.

## Framework findings and evidence

This repository is evidence-led. Proposed control additions or revisions should identify a security property and scoped claim, its enforcement boundary, and evidence that could verify it. Use the [canonical constitution](FRAMEWORK.md) and [control schema](controls/control-schema.yaml). Do not treat schema shape or a written control as proof of operational effectiveness.

Use primary sources where practical. Keep vendor examples as implementation evidence, not universal requirements. Clearly label inference. Avoid copying source wording when a generalized control can be stated independently.

The completed Wave 3 work retains the frozen controls and schema. Record proposed control/schema corrections separately under `research/change-proposals/`; do not merge them without explicit human approval. Changes to the frozen architecture require an explicit architecture-change proposal and decision under the [constitution](FRAMEWORK.md#architecture-change-rule). Open questions and contradictions remain useful inputs to that process. Preserve accepted IDs, golden examples and research history. Record source facts, framework inference and normative decisions separately. A new property requires a granularity decision and adversarial review; a new vendor example does not by itself justify a new control.

For a concrete finding, include the exact reference and revision, the scenario,
expected versus actual interpretation, and why existing requirements do not
already answer it. A suggestion can start as an issue; a complete proposal is
not an entry requirement. Maintainers classify findings as explanation, tooling,
assessment, schema, control or architecture work before choosing a change path.

## Pull requests

1. For a substantial change, open an issue to establish the problem and scope.
2. Fork the repository, create a focused branch, and link the issue in your PR.
3. Keep unrelated changes and generated caches out of the diff. Preserve history
   and historical evidence instead of regenerating it to match current tools.
4. For tooling behavior changes, add a reproducing regression and run
   `python scripts/check.py`. For Atlas interactions, also run the Chromium
   tests documented in the development guide. For prose-only changes, check
   references and state which reading journey you reviewed.
5. Explain what changed, why, how you checked it and any remaining uncertainty.
   Draft PRs and requests for help are welcome.

Maintainers review scope, evidence, clarity and compatibility. Passing CI does
not adopt a normative proposal. See [governance](GOVERNANCE.md) for decision
authority. There is no guaranteed review time or requirement to accept a PR.

Only submit material you have the right to contribute. Identify third-party
material and its terms; link to sources rather than copying substantial text.
AI-assisted contributions follow the same evidence, rights and review rules.
The human submitter is responsible for checking generated content and must
describe any material verification limits.

## License and credit

By intentionally submitting a contribution for inclusion, you offer it under
the license applicable to that material in [LICENSE](LICENSE): CC BY 4.0 for
framework/documentation/structured content and Apache-2.0 for software/tooling.
Retain third-party notices and identify any exception before submission. No
copyright assignment or separate contributor agreement is required by this
project. See [attribution guidance](ATTRIBUTION.md) for crediting Ari Kouhia
(@sirgary82), the original framework, and later contributions.
