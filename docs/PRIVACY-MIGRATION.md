# Historical Git references

The public repository uses privacy-normalized Git history. Author identity is
**Ari Kouhia <48389574+sirgary82@users.noreply.github.com>**; personal workstation
paths in historical files use `${WORKSPACE}`, `${WORKTREE}` and `${USER_HOME}`.

## Preserved evidence

The migration preserved the 71 original commits' parent relationships, dates and
file sets. Identity fields and personal contact/path text were normalized;
platform committer attribution was retained. The 15 protected framework, catalog
and schema files are byte-for-byte unchanged.

[The migration manifest](../provenance/privacy-history-map.json) records:

- Original commit IDs and their corresponding public commit IDs.
- Original and normalized blob IDs and SHA-256 digests for the ten affected
  historical file versions.
- Unchanged hashes for the 15 protected files.
- Verification of topology, dates, file sets and unchanged remaining blobs.

Historical validation records retain their original commit IDs, input digests,
result counts and outcomes. Six originally platform-signed commits lost their
signatures when their contents or ancestry changed. Those signatures do not
authenticate the rewritten commits. Path placeholders identify redactions,
not locations where commands were rerun.

## Looking up a historical commit

Resolve an original ID before using it with Git:

```bash
python controls/validation/history_provenance.py resolve ORIGINAL_COMMIT_ID
git show RESOLVED_COMMIT_ID
```

Full IDs and unambiguous original abbreviations are supported. The resolver
rejects malformed or ambiguous mappings and duplicate targets. It pins the
reviewed manifest digest to detect unintended changes.

To verify the manifest and protected files, or run the current checks:

```bash
python controls/validation/history_provenance.py verify
python scripts/check.py
```

Current validators use this resolver for historical references. Public CI needs
only the public history and checked manifest. Historical mapping, release and
replay harnesses retain their original input scope and digests; they are records
of those executions rather than current validation gates. A mapped public commit
supports content comparison, not exact replay of redacted original bytes.
