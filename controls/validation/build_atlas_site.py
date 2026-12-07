#!/usr/bin/env python3
"""Package Atlas for project-path hosting, with compatible tagged data snapshots."""
from __future__ import annotations

import argparse
from html import escape
import io
import json
from pathlib import Path
import re
import shutil
import subprocess
import tarfile
import tempfile

import render_graph as rg


REPO = "https://github.com/sirgary82/secure-agentic-sdlc-publication"
RELEASE_TAG = re.compile(r"v[0-9]+\.[0-9]+(?:\.[0-9]+)?(?:-[A-Za-z0-9.-]+)?\Z")


def git(root: Path, *args: str) -> str:
    return subprocess.check_output(["git", "-C", str(root), *args], text=True).strip()


def write_atlas(source: Path, template: Path, output: Path, commit: str,
                label: str, versions_link: str, latest_link: str) -> None:
    data = rg.build(source / "controls/controls.yaml", source / "controls/catalog-index.yaml", root=source)
    data["meta"]["commit"] = commit[:12]
    output.mkdir(parents=True, exist_ok=True)
    payload = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    html = template.read_text(encoding="utf-8")
    if rg.PLACEHOLDER not in html:
        raise ValueError("Atlas template lacks its data placeholder")
    footer = (f'<footer class="wrap"><p>{escape(label)} · '
              f'<a href="{REPO}/tree/{commit}">Source {commit}</a> · '
              f'<a href="{latest_link}">Latest Atlas</a> · '
              f'<a href="{versions_link}">Versions</a> · '
              f'<a href="{REPO}/issues/new?template=feedback.yml">Give feedback</a></p>'
              '<p>Secure Agentic SDLC Framework by Ari Kouhia (@sirgary82). '
              f'Framework content: <a href="{latest_link}licenses/CC-BY-4.0.txt">CC BY 4.0</a>; '
              f'tooling: <a href="{latest_link}licenses/Apache-2.0.txt">Apache-2.0</a>. '
              'A navigation view, not a deployment assurance verdict.</p></footer>')
    document = ('<!doctype html><html lang="en">'
                '<meta name="viewport" content="width=device-width, initial-scale=1">' +
                html.replace(rg.PLACEHOLDER, payload) + footer + '</html>\n')
    (output / "index.html").write_text(document, encoding="utf-8")
    (output / "graph.json").write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")


def build_site(root: Path, output: Path) -> dict:
    root, output = root.resolve(), output.resolve()
    if output.exists() and any(output.iterdir()):
        raise ValueError("Site output must be an empty or new directory")
    commit = git(root, "rev-parse", "HEAD")
    template = root / "controls/validation/explorer.template.html"
    write_atlas(root, template, output, commit, "Current build", "versions/", "./")
    (output / ".nojekyll").touch()
    shutil.copytree(root / "LICENSES", output / "licenses")
    shutil.copyfile(root / "NOTICE", output / "NOTICE.txt")
    shutil.copyfile(root / "LICENSE", output / "LICENSE.txt")
    versions, skipped = [], []
    for tag in git(root, "tag", "--list", "--sort=-version:refname").splitlines():
        if not RELEASE_TAG.fullmatch(tag):
            continue
        revision = git(root, "rev-parse", f"{tag}^{{commit}}")
        if subprocess.run(["git", "-C", str(root), "merge-base", "--is-ancestor", revision, commit], check=False).returncode:
            skipped.append({"tag": tag, "reason": "not an ancestor of the current build"})
            continue
        present = subprocess.run(["git", "-C", str(root), "cat-file", "-e", f"{revision}:controls/validation/explorer.template.html"],
                                 stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=False)
        if present.returncode:
            skipped.append({"tag": tag, "reason": "predates Atlas source data and template"})
            continue
        with tempfile.TemporaryDirectory(prefix="sasdlc-version-") as temp:
            source = Path(temp)
            archive = subprocess.check_output(["git", "-C", str(root), "archive", "--format=tar", revision])
            with tarfile.open(fileobj=io.BytesIO(archive)) as files:
                files.extractall(source, filter="data")
            # Use current, checked navigation code with the historical tag's data.
            write_atlas(source, template, output / "versions" / tag, revision,
                        f"Snapshot {tag}", "../", "../../")
        versions.append({"tag": tag, "source_commit": revision, "path": f"versions/{tag}/index.html"})
    version_dir = output / "versions"
    version_dir.mkdir(exist_ok=True)
    rows = "".join(f'<li><a href="{escape(v["tag"])}/index.html">{escape(v["tag"])}</a> '
                   f'— {v["source_commit"][:12]}</li>' for v in versions)
    unavailable = "".join(f'<li>{escape(v["tag"])}: {escape(v["reason"])}</li>' for v in skipped)
    page = ('<!doctype html><html lang="en"><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width, initial-scale=1">'
            '<title>SASDLC Atlas versions</title><body><main>'
            '<h1>SASDLC Atlas versions</h1><p><a href="../">Latest Atlas</a></p>'
            '<p>Archives use the tagged framework data with the current navigation renderer. '
            'Source links identify the exact historical commit.</p>'
            f'<ul>{rows}</ul>' + ('' if versions else '<p>No compatible release tags have been published yet.</p>') +
            (f'<h2>Unavailable snapshots</h2><ul>{unavailable}</ul>' if skipped else '') +
            '</main></body></html>')
    (version_dir / "index.html").write_text(page, encoding="utf-8")
    result = {"source_commit": commit, "versions": versions, "skipped_versions": skipped}
    (output / "versions.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out-dir", type=Path, required=True)
    args = parser.parse_args()
    result = build_site(rg.ROOT, args.out_dir)
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
