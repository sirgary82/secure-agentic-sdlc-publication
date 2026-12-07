# Privacy-preserving history migration

On 2026-12-07 the owner authorized normalization of their Git identity to
**Ari Kouhia <48389574+sirgary82@users.noreply.github.com>** and removal of
personal workstation paths, while keeping the repository private.

## Preserved provenance

The rewrite retains all 71 original commits, parent relationships, commit dates
and file sets. Only the owner's identity fields, personal path text and any
matching personal contact text are normalized. Platform committer attribution
is retained. Frozen framework/catalog/schema files remain byte-for-byte unchanged.

[The migration manifest](../provenance/privacy-history-map.json) records:

- Original commit IDs and the corresponding sanitized commit IDs.
- Original and sanitized Git blob IDs and SHA-256 digests for the ten historical
  blobs whose path text changed, with their affected file paths.
- Unchanged hashes for 15 protected framework, catalog and schema files.
- The checks performed against the original private history: topology, dates,
  file sets and unchanged nonredacted blobs.

Original IDs in historical records remain identifiers of the original evidence;
they are not falsely relabeled as the new Git objects. Historical result counts,
outcomes and recorded input digests are retained. The private recovery bundle
outside this repository preserves the exact original objects and signatures.
Six original platform-signed commits necessarily lose their original signatures
when their signed contents/ancestry change; the rewrite does not claim that
those signatures authenticate the sanitized objects.

`${WORKSPACE}`, `${WORKTREE}` and `${USER_HOME}` are portable redaction tokens,
not evidence that the historical command ran at a new physical location.

## Validation and historical references

Current validators explicitly translate historical Git lookups through
`controls/validation/history_provenance.py`; they still require the same frozen
file and record hashes. They do not install Git replace refs, keep private old
objects, skip provenance, or regenerate old result artifacts to manufacture a pass.

The resolver pins the exact reviewed manifest digest and rejects duplicate
targets. This prevents a map edit from silently substituting another valid
commit. The pin attests to the independently checked migration; it does not
reconstruct the original private commit bytes from a hash alone.

```bash
python controls/validation/history_provenance.py verify
python controls/validation/history_provenance.py resolve ORIGINAL_COMMIT_ID
python scripts/check.py
```

The resolver accepts full IDs and unambiguous original abbreviations. A missing
mapping leaves normal Git behavior intact for an original checkout; malformed
or ambiguous mappings fail. For a manual historical lookup, resolve its original
ID and use the returned sanitized ID with `git show`.

The old mapping/release/replay harnesses remain historical programs with pinned
input scope and digests, not current gates. They must not be presented as an
exact replay of redacted original bytes. Use the private original bundle for
exact historical verification, and the manifest plus current checks for the
sanitized counterpart. No original private objects are needed by public CI.

## Remote retention in the original repository

Replacing ordinary branches does not erase GitHub's read-only pull-request refs,
cached commit views, old workflow logs/artifacts or copies in other clones.
The six existing pull requests and provider-retained objects must be assessed
before changing visibility. The owner must use GitHub's supported removal process
where available, or choose a separate clean publication repository while keeping
the original private. Do not claim a force push alone purges the provider.

The original private recovery copy must never be pushed back into sanitized
history. Existing clones need a fresh checkout or careful migration; merging an
old branch would reintroduce the removed identity/path information.

## Separate private publication candidate

The owner selected a separate standalone repository,
`sirgary82/secure-agentic-sdlc-publication`, for future publication. Only the nine
sanitized ordinary heads are copied; original PR refs, replace refs, backups,
workflow artifacts and recovery data are excluded. This is not a GitHub fork.

The sanitized history and this manifest are preserved unchanged. Current
operational links point to the publication candidate; historical records keep
their original project URLs and IDs as provenance. CI resolves the recorded
historical IDs through the same pinned manifest and frozen-content checks.

Keep both repositories private for now. A later public launch must verify the
publication repo's own refs and objects rather than assuming a branch rewrite
purged the original provider. The original repository and recovery bundle remain
private even if the separate publication candidate is later opened.

Reference: [GitHub sensitive-data removal guidance](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository).
