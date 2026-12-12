## 1. History Graft

- [ ] 1.1 Record the expected old refs with full SHAs (`master` at the scaffold root, the approved proposal commit on `split-agentsmgr-package`) and preserve them under `refs/heads/pre-graft/*`; confirm the pinned source SHA and that every keep-set path exists at it
- [ ] 1.2 In a disposable scratch clone, create an `import` branch at the full pinned SHA, filter it to the keep-set, fetch it, and confirm before any replay that `git ls-tree -r` of the keep-set paths at the fetched tip equals the same listing at the pinned SHA
- [ ] 1.3 Replay the scaffold and proposal commits onto the imported root; verify the scaffold replay by nonempty, line-for-line equality of `git diff-tree -r --raw --no-commit-id --root <old scaffold>` (root against the empty tree) and `git diff-tree -r --raw --no-commit-id <replayed scaffold>` (imported tip to replayed scaffold); record proposal patch equivalence with `git range-diff` from the scaffold root to the cleaned proposal against the replayed pair; repeat strict OpenSpec validation; record the exact imported and replayed SHAs
- [ ] 1.4 Once the shared-ref state has been established with the operator (fresh `git ls-remote` receipts with exit status for every configured remote) and the replay report required by design D1 has been verified, replace local `master` with the replayed scaffold commit by compare-and-swap on the expected old ref

## 2. Template Adoption

- [ ] 2.1 Render `python-project-common` `v1.63.7` into a scratch directory with the recorded answers and the Python 3.12 baseline data file
- [ ] 2.2 Sync the render into the repository, restoring package-owned paths from the imported tip
- [ ] 2.3 Review the rendered diff file by file and commit it with the template ref in the message

## 3. Keep-Set Adjustments

- [ ] 3.1 Remove antigravity tests 213-215 and 218-224, their decorators, and the helpers `_render_antigravity_mcp_config`, `_assert_no_env_block`, `_render_exclude_patterns`, and `_shim_path` from `tests/test_000_agentsmgr/test_210_antigravity.py`, keeping tests 210-212 and 216-217 and the imports they still use; record the sanctioned exception
- [ ] 3.2 Trim documentation to the pages the docs build needs, and update `sources/agentsmgr/README.md` and root `README.rst` for the new home as the documentation-only exception to byte parity
- [ ] 3.3 Add a Towncrier fragment describing the repository split
- [ ] 3.4 Enumerate every call site of a helper that reads outside this repository and confirm that no retained test reaches outside it

## 4. Validation

- [ ] 4.1 Run the byte-identical check for package sources, tests, fixtures, and packaged data against the pinned source commit, allowing only the two sanctioned exceptions
- [ ] 4.2 Run the test suite, linters, and `docsgen`; build the wheel and sdist without publishing and read back their contents and metadata; install the built wheel into a fresh environment and run `agentsmgr --version`, `--help`, and `detect` in a temporary project; build the host-platform PyInstaller executable
- [ ] 4.3 Confirm that the rendered release wiring uses `emcd-agents` for distribution identity and `agentsmgr` for import package and console script
- [ ] 4.4 Sync the delta specs into the main specs and run `openspec validate --all --strict`

## 5. Notebook Migration

- [ ] 5.1 Build the migration manifest from the `agents-common` notebook (old selector, kind, title, state, tags, body fingerprint) and create the append-only mapping note in this project's notebook
- [ ] 5.2 Copy phase: for each item, append the `intent` entry, adopt an exact prior copy or create the destination, repair the body by fingerprint-guarded replace, read back all five migrated fields, and append the `copied` entry; delete nothing
- [ ] 5.3 Write the index note in `agents-common`, marking any item left in `conflict`
- [ ] 5.4 Guarded cleanup, only after lane quiescence is confirmed and separately authorized: compare all five migrated fields at both ends with the snapshot, delete the source only on a full match, and mark `deferred` on any mismatch or unreadable destination; then verify counts and spot-reads
