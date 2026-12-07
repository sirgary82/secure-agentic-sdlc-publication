# SASDLC Atlas

Atlas is an interactive reading view over repository **v0.2**, whose Architecture
**v0.1** and Normative Control Catalog **v0.1** remain frozen. It provides:

- A framework map covering domains, lifecycle, capability and assurance.
- A dependency explorer with four worked profiles and a custom workflow view.
- Constructed Wave 3 attack scenarios, filterable by composition invariant.

Atlas is a navigation aid. Profiles and custom toggles do not decide actual
deployment applicability or establish assurance.

## Hosted Atlas

The prepared URL is
[sirgary82.github.io/secure-agentic-sdlc-publication](https://sirgary82.github.io/secure-agentic-sdlc-publication/).
It becomes live after [public-launch activation](../docs/PUBLIC-RELEASE.md#launch-sequence).
Until then, use local preview below.

Publishing remains off until Pages is configured and the Actions repository
variable `ATLAS_PAGES_ENABLED` is set to `true`. After activation, checked pushes
to `main` update the latest view automatically.
Compatible version tags rebuild `versions/` with tagged data snapshots using
the current navigation renderer and exact source-commit links. Pull requests
never deploy, and superseded builds cannot replace current main. Hosted pages
include feedback and attribution links so they replace temporary shared artifacts.

## Generate and view

From the repository root, complete the [Python setup](../docs/DEVELOPMENT.md#setup).
Then generate HTML and JSON into a temporary directory, outside tracked sources:

```bash
python controls/validation/render_graph.py --out-dir /tmp/sasdlc-atlas
python -m http.server 8000 --bind 127.0.0.1 --directory /tmp/sasdlc-atlas
```

Open [the local Atlas](http://127.0.0.1:8000/explorer.html) while the server is
running. Stop it with Ctrl+C. You can also open the generated `explorer.html`
directly in a browser. Use a different output directory if `/tmp` is unavailable.

The generated page embeds its data; it does not fetch the catalog at runtime.
Its optional Google Fonts stylesheet makes external requests; system fallback
fonts work offline. Browser tests block those font requests. Regenerate after
changing source data or the template: generated pages are snapshots, and display
the source commit rather than updating automatically.

To preview the full Pages package, including version navigation and attribution,
choose a new or empty output directory:

```bash
python controls/validation/build_atlas_site.py --out-dir /tmp/sasdlc-atlas-site
python -m http.server 8000 --bind 127.0.0.1 --directory /tmp/sasdlc-atlas-site
```

Open `http://127.0.0.1:8000/`. Full Git history is required for tagged snapshots;
the builder refuses to overwrite a nonempty directory. See [LICENSE](../LICENSE)
for the CC BY 4.0 framework content and Apache-2.0 UI/tooling split.

## Test and contribute

[Development instructions](../docs/DEVELOPMENT.md#validation) describe component
checks and Chromium smoke tests. Renderer tests live in
`controls/validation/test_render_graph.py`; interaction tests live in
`tests/browser/test_atlas_browser.py`. Source data remains in the canonical
framework, catalog, profiles and composition documents. Do not edit frozen
requirements to change a navigation view.
