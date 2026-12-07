# Public feedback launch

Repository v0.2 is open for public review. The publication repository is public;
the original remains private. Atlas Pages activation and a GitHub Release/tag
remain separate steps.

## Repository roles

The public review repository is **`sirgary82/secure-agentic-sdlc-publication`**. It is
a standalone repository seeded only from the sanitized ordinary branch heads,
not a GitHub fork or a mirror of the original provider refs.

The original **`sirgary82/secure-agentic-sdlc`** remains private with its retained
PR records and recovery provenance. Do not change the original's visibility or
copy its PR refs, caches or private recovery bundle into the publication repo.
Historical documents intentionally retain their original IDs and project URLs;
use the checked privacy-provenance map to locate sanitized counterparts here.

The project packages frozen Architecture v0.1 and Catalog v0.1, worked profiles,
synthetic validation, draft validators and Atlas. Public feedback can improve
explanation, tools and assessment usability, and challenge the baseline through
explicit proposals. It is not deployment certification or a finished commercial service.

## License and credit

The owner approved CC BY 4.0 for original framework/docs/structured content and
Apache-2.0 for software/tooling, with **Ari Kouhia (@sirgary82)** credited as the
original author. LICENSE maps the scope; LICENSES contains full texts and
ATTRIBUTION.md provides a suggested credit. Preserve other contributors' and
third-party notices too.

## Launch sequence

Before changing visibility:

- [ ] Review the preparation PR and passing CI, including site packaging and Chromium.
- [ ] Confirm licensing, credit, contribution terms, governance and security policy.
- [ ] Review tracked files and reachable Git history for material not intended
      for publication, including credentials, private data and author addresses.
      A recognizable-credential pattern scan is useful but not a full audit.
- [ ] Verify frozen source hashes are unchanged and any path-only privacy
      redactions to historical evidence have original/sanitized digest records.
- [ ] Complete the [privacy migration checks](PRIVACY-MIGRATION.md) for this
      standalone publication repo: sanitized heads only, no inherited PR refs,
      and no original private commit objects. Keep the original repo private;
      its provider-retained history is not part of this publication candidate.
- [ ] Obtain the owner's final approval to expose this repository and its history.

At activation:

1. Make only `secure-agentic-sdlc-publication` public after final approval.
   Keep the original `secure-agentic-sdlc` private.
2. Keep Issues enabled. Enable GitHub private vulnerability reporting and check
   **Security → Advisories → Report a vulnerability** before inviting reports.
   Check issue forms, security-policy links and the PR template through GitHub.
3. Configure GitHub Pages publishing to **GitHub Actions**. Keep the
   `github-pages` deployment environment restricted to trusted release work.
   After configuring Pages and its environment, set the Actions repository
   variable `ATLAS_PAGES_ENABLED` to `true`. Leave it unset to keep publishing off.
4. Run **Validate framework and Atlas** on `main`. Successful validation packages
   the site. Deployment runs only with `ATLAS_PAGES_ENABLED=true`,
   for a public repository and a non-PR event,
   after checks pass and while the source is still the current main commit.
5. Verify [the Atlas URL](https://sirgary82.github.io/secure-agentic-sdlc-publication/): map,
   profiles/custom workflow, filters, source, attribution, feedback and version
   links. Change wording that calls the URL planned after it is verified live.
6. Set the GitHub description to `Secure Agentic SDLC: framework, control catalog
   and Atlas for public review. Repository v0.2; frozen architecture/catalog v0.1.`
   Set the homepage to the verified Atlas URL. Suggested discovery topics:
   `agentic-ai`, `secure-sdlc`, `ai-security`, `security-framework`, `threat-modeling`.
7. If the owner chooses a GitHub Release, create `v0.2` at an exact reviewed main
   commit and publish a bounded public-review description. Do not overwrite an
   existing tag or present historical candidate validation as a fresh report.

Visibility and release publication are separate decisions. No tag or version
bump is required to accept feedback. Later tooling/docs releases can have their
own versions without renaming frozen Architecture v0.1 or Catalog v0.1.

## Atlas publishing and versions

The validation workflow packages Atlas after component and browser checks.
Pushes to main refresh the latest page; `v*` tag pushes rebuild compatible
archives. A tag build checks out and validates current main, so an older tag
cannot roll back the latest page. Deployment checks source freshness again.

`versions/` lists tags matching `vMAJOR.MINOR`, optionally with `.PATCH` and a
prerelease suffix. Only ancestors of the checked source are eligible. Tags
predating Atlas are listed as unavailable. Archives use tagged framework data
with the current checked navigation renderer, and link to exact source commits;
they are not byte-identical historical HTML bundles. Incompatible tagged data
stops the build for explicit review.

PRs build/test without deploying. Private repositories and repositories without `ATLAS_PAGES_ENABLED=true` skip
public Pages upload and deployment. Generated `_site/` is ignored and not committed. Temporary
artifact sharing is unnecessary once the site is live.

## Suggested announcement

> I'm opening the Secure Agentic SDLC Framework for public review. It connects
> agentic development threats to security properties, enforcement and evidence.
> Repository v0.2 includes a 17-control catalog, worked profiles, synthetic
> composition scenarios, validation tools and an interactive Atlas.
>
> I'd value feedback from developers, platform teams, security practitioners and
> researchers: what is unclear, what does not fit your workflows, and which
> examples or counterexamples should we examine? Questions and reading feedback
> are welcome; you do not need to submit code.
>
> Framework/docs are CC BY 4.0; tooling is Apache-2.0. Commercial reuse is welcome
> under those terms, with appropriate attribution. This is a bounded
> framework/research release, not deployment certification.
>
> — Ari Kouhia (@sirgary82)

Include repository and verified Atlas URLs when publishing. Preparing this text
does not send an announcement or publish a release.
