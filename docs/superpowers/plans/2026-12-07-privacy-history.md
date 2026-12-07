# Privacy History Cleanup Plan

**Goal:** Normalize the owner's Git identity and personal paths without changing
frozen requirements or silently discarding validation provenance. Keep private.

1. Back up all advertised remote refs and original local metadata privately,
   outside the publication repository. Preserve untracked notes.
2. Rewrite a disposable mirror, retaining commits/topology/dates, using the
   approved public identity and portable path tokens.
3. Verify every old/new tree: unchanged file sets and all nonredacted blobs;
   verify protected files are identical; record old/new commits and evidence hashes.
4. Add explicit historical-ID resolution to current validators, with regressions
   for full/short IDs, ambiguity, malformed maps, missing targets and frozen tampering.
5. Run provenance, catalog, assessment, composition, freeze, model, example,
   Atlas and browser checks; obtain one independent whole-change review.
6. Replace ordinary remote heads using exact leases after checking no concurrent
   changes. Do not push old refs, backups or Git replace refs.
7. Migrate the local checkout to clean objects, preserve untracked files, set
   repo-local future commit identity and verify local/remote agreement.
8. Re-scan actual reachable metadata and blobs without replacement aliases, and
   separately report GitHub's read-only PR/provider retention. Keep private.
