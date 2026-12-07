# Public Feedback Preparation Plan

**Goal:** Prepare the existing repository v0.2 for public review and contributions.

**Approach:** Use GitHub Issues for initial feedback, structured issue forms for
framework findings and tooling bugs, and a short PR checklist. Add clear
maintainer decisions, respectful-participation expectations, a security-reporting
policy and an actionable launch checklist. Keep the framework and research
history intact. The owner approved CC BY 4.0 for framework/docs/structured
content and Apache-2.0 for tooling, with credit to Ari Kouhia (@sirgary82).

The owner subsequently requested GitHub Pages hosting for Atlas. Prepare a static
site build and checked deployment from `main`, plus archives of compatible tagged
versions. Integrate with the existing validation workflow; pull requests must not
deploy. GitHub Discussions remains optional later work. This preparation does
not change repository visibility or publish a release. Those actions expose repository
history publicly and require a final review of the prepared result.

## Tasks

1. Expand `CONTRIBUTING.md` with feedback routes, entry-level contributions,
   evidence expectations, setup/testing links and the frozen-change proposal path.
2. Add `.github/ISSUE_TEMPLATE` forms for framework feedback and tooling bugs,
   a general feedback option, and `.github/pull_request_template.md`.
3. Add `CODE_OF_CONDUCT.md`, `SECURITY.md`, and `GOVERNANCE.md` with the actual
   owner/maintainer role, no invented contact details, service levels or committee.
4. Add a public-review invitation to README and `docs/PUBLIC-RELEASE.md` with
   the launch sequence, publication decisions and a ready-to-use announcement.
5. Add the owner's chosen license only after their answer; leave a real launch
   blocker if the owner elects to defer the licensing decision.
6. Validate YAML forms, links, community consistency and the existing component
   and browser checks; obtain one fresh review. Check tracked/history content
   for recognizable credential patterns without treating this as a full audit.
7. Push a reviewable PR, wait for CI, and report the concrete public-launch
   steps still requiring owner approval. Preserve original untracked files.
8. Add a tested static-site packager and GitHub Pages deployment after validation.
   Use relative links for the project URL, expose the source revision, rebuild
   compatible release-tag archives, and prevent stale runs overwriting current
   main. Prepare the launch URL without claiming it is live before deployment.

## Constraints

- Repository v0.2, Architecture v0.1 and Catalog v0.1 stay unchanged.
- Frozen requirements, schemas, index, historical research and release evidence
  remain byte-for-byte unchanged.
- No confidential vulnerability details in public issues or PRs. GitHub private
  vulnerability reporting must be enabled and checked at public launch; until
  then, the policy must describe its actual availability honestly.
- General feedback must not require expertise, a PR, or a full assessment.
- Issue forms must not depend on labels, assignees or Discussions that do not
  exist. Do not invent a security email or promise response times.
- Any change of repository visibility or GitHub release publication is a final,
  separately reviewable operation after the preparation is complete.
