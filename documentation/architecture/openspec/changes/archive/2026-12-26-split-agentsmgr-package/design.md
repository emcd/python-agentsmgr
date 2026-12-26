## Context

`agents-common` hosts three things in one repository: the Copier template (`template/`), the managed distribution content (`components/` → `distribution/`), and the `agentsmgr` Python package (`sources/agentsmgr`, PyPI `emcd-agents`). Template, content, and package share one `v*` tag line, so the CLI cannot release independently of content. The split is tracked at `agents-common:todos/agentsmgr/15`.

This repository was scaffolded from the `agents-common` Copier template at `v1.0a21-5-ge53e025` and holds only that scaffold and this proposal. Decisions of record (2026-12-12):

- **Operator**: `generate` stays in agentsmgr; the PyPI name stays `emcd-agents`; history is preserved; the spec split is delegated to the Agents Owner and the Agentsmgr Owner.
- **Advisor** (consultation): move as a behavior-preserving Python baseline; do not decide the Rust rewrite now; one release owner at a time.
- **Agents Owner**: history keep-set, spec-split rule, version line, notebook move, and the calls recorded in D3 and D5.
- **Template Owner**: `python-project-common` adoption procedure; `__version__` is the version source; `v[1-9]+.*` tags drive the releaser.
- **Coordinator**: Tier-1 review at Reviewer General; Tier-2 at Advisor on escalation; single-owner merge.

## Goals / Non-Goals

**Goals:**

- This repository builds, tests, and releases the `agentsmgr` package from its first merged state.
- Package sources, tests, fixtures, and packaged data are byte-identical to `agents-common` at the pinned source commit, except the sanctioned exceptions in D3.
- Package history is preserved in this repository.
- The package release line is independent of the `agents-common` template and content line, with PyPI continuity.
- Code-owned specs live with the code; content-owned specs stay with the content.

**Non-Goals:**

- Any CLI behavior change.
- Removing the package or its release route from `agents-common` (the Agents Owner's change).
- A template upgrade beyond `v1.63.7`.
- The Rust rewrite question.
- The Dispositor transition.
- A `min-cli-version` fail-fast in the Copier data file (new-repository backlog).
- Black-box and golden fixture capture (follow-up change).

## Decisions

### D1. History: filtered graft, bound to a pinned source ref

The source is pinned to `agents-common` commit `e53e025665cf569a76e1098d3d5508ff4436c472`. Since the pin, `agents-common` has advanced to `617b79281ffc4dc4c53355ecfcb60348855fbf51`, whose only keep-set change is its narrowing of `tag-based-releases`, a requirement this change replaces in full. The pin stays at `e53e025`, the state this proposal was reviewed against. Re-pinning is an explicit decision: it records the keep-set diff between the old and the new pin, and repeats the verification below.

Mechanism:

1. Record the expected old refs with full SHAs: `master` at the scaffold root, the reviewed stack tip, and the cleaned proposal commit on `split-agentsmgr-package` after autosquash. Preserve them under `refs/heads/pre-graft/master`, `refs/heads/pre-graft/reviewed`, and `refs/heads/pre-graft/split-agentsmgr-package`, so that the review record and the range-diff comparison keep resolving after the replay.
2. Clone `agents-common` with `--no-hardlinks` into a disposable scratch directory, create a branch `import` at the full pinned SHA, and confirm that it points at that commit. Filtering `master` instead would import whatever `agents-common` has moved to.
3. Filter the `import` ref to the keep-set with `git filter-repo` if it is available, otherwise with `git filter-branch --index-filter --prune-empty`.
4. Fetch the filtered `import` ref into this repository. Before any replay, verify the fetched tip against the pinned commit: `git ls-tree -r` of every keep-set path at the fetched tip equals the same listing at the pinned SHA, and the commit count and root identity match the plan. Refuse on mismatch.
5. Replay the scaffold and proposal commits onto the imported root with `git rebase --onto FETCH_HEAD --root split-agentsmgr-package`.
6. Replace the local base by compare-and-swap: `git update-ref refs/heads/master <replayed scaffold commit> <scaffold root SHA>`. The expected old value makes the replacement refuse if `master` moved. `master` is still at the scaffold root at this point, because the stack merges as a unit only after it is approved (D2).

Consequences:

- Imported commits get new hashes, so `agents-common` hashes for package commits do not resolve here. Reviews in the `agents-common` notebook that cite package commits remain valid in `agents-common`.
- The scaffold and proposal commits are replayed, so their hashes change after the proposal has been reviewed. Proposal patch equivalence is recorded with `git range-diff` from the scaffold root to the cleaned proposal commit against the replayed pair, with equivalent pairs only. That range excludes the scaffold commit itself, so the scaffold replay is verified separately, root against the empty tree on one side and against the imported tip on the other: `git diff-tree -r --raw --no-commit-id --root <old scaffold>` and `git diff-tree -r --raw --no-commit-id <replayed scaffold>` must both be nonempty and equal line for line, which means the same paths with the same modes and blob ids. The old scaffold is a root commit, so without `--root` the first command prints nothing. A whole-tree comparison between the two scaffold commits does not apply, because the replayed commit's parent is the imported tip. The exact SHAs are recorded: old scaffold, cleaned proposal, imported tip, replayed scaffold, replayed proposal.
- Replaying makes the stack unrelated to the pre-graft `master`, so an ordinary merge cannot deliver the single-root history. Step 6 is what delivers it, and it rewrites a local default branch: it runs only after the operator has authorized it.
- Whether any ref is shared is not established by this proposal. From the author's checkout, `git ls-remote origin` exits 0 with no refs; Reviewer General could not reach the configured Dropbox path as a Git repository from their checkout. A single-seat observation is not a shared-state receipt. Before step 6, the author records a fresh `git ls-remote` receipt with its exit status for every configured remote, and the operator establishes whether any ref is shared. If one is, step 6 also needs an operator-authorized force push for it, and the `pre-graft/*` refs stay until the operator confirms the replacement.
- `agents-common` is never modified, and the scratch clone is deleted after verification.

Who verifies the replay: the author produces the proposal range-diff, the scaffold raw-diff equality, the recorded SHAs, and a repeat of `openspec validate --all --strict`. Reviewer General verifies that report before the template adoption commit is written. Step 6 waits for the same verification, for the shared-ref state, and for the operator's authorization.

Alternatives considered:

- **Re-initialize this repository**: would discard the scaffold and proposal commits for no gain.
- **Merge of unrelated histories**: preserves the reviewed hashes but leaves two roots permanently. Rejected in favor of a single-root linear history.
- **Plain-text log artifact**: loses blame and bisect. Kept only as a fallback if the filter cannot be run.

Verification, read back after apply:

- kept paths at the imported tip are byte-identical to the pinned source commit (`git ls-tree -r` comparison);
- the commit count and root identity match the plan;
- the working tree is clean and the scaffold files are intact.

### D2. Commit sequence and acceptance

The proposal commit sits on the scaffold root. After approval, the move stack is:

1. Graft (D1).
2. Template adoption (D4).
3. Keep-set adjustments: carve out antigravity tests 213-215 and 218-224, their decorators and helpers, trim documentation to the pages the build needs, update `sources/agentsmgr/README.md` and root `README.rst` for the new home, add a Towncrier fragment, and complete the vulture allowlist described in D4.
4. Spec sync.

Acceptance at the tip of the move stack:

- the byte-identical check passes for package sources, tests, fixtures, and packaged data, with only the two exceptions in D3;
- the test suite and linters are green, and `agentsmgr --version` reports `1.0a22`;
- `docsgen` is green;
- a nonpublishing artifact build at the exact move tip succeeds (`hatch build`). Read-back of the built artifacts shows the wheel carrying `agentsmgr/` with `agentsmgr/data/configuration/general.toml` and metadata `Name: emcd-agents` and `Version: 1.0a22`, and the sdist carrying `sources/agentsmgr` and `data/`;
- a clean install of the built wheel into a fresh environment runs `agentsmgr --version`, `agentsmgr --help`, and `agentsmgr detect` in a temporary project;
- the host-platform PyInstaller executable builds at the move tip. The other three platform legs cannot be built locally; D6 proves them before the first real publication;
- no test reaches outside this repository;
- the stack merges as a unit. Intermediate stack commits are private review commits and are not expected to be green on their own.

The imported root is a historical commit from `agents-common` and cannot be green in isolation, so the "build, test, and release from the first commit" bar is applied at the tip of the move stack, which is the first state merged to the default branch as a unit. The Agents Owner confirmed this reading on 2026-12-18: the bar applies to the first state merged to the default branch, the imported root stays a pristine historical commit, and the move is not squashed.

### D3. Keep-set

| Path | Why |
|---|---|
| `sources/agentsmgr` | the package |
| `tests/test_000_agentsmgr` | package tests |
| `tests/data` | test fixtures |
| `data/` | packaged data (`configuration/general.toml`); the build maps it to `agentsmgr/data` and the executable bundles it, while the template's data directory supplies only `.gitignore` |
| `.auxiliary/data` | Towncrier fragments directory and the Copier data file the build needs |
| `pyproject.toml` | build and release configuration; template-only bits are trimmed as a follow-up |
| `pyinstaller.spec` | standalone executables |
| `README.rst` | PyPI long description for `emcd-agents` |
| `documentation/changelog.rst` | package changelog |
| `documentation/api.rst`, `documentation/devapi.rst` | package API pages |
| `.github/workflows/releaser.yaml`, `tester.yaml`, `core--initializer.yaml` | release and test automation |
| `documentation/architecture/openspec/specs/{cli-tooling,multi-tool-support,tag-based-releases}` | code-owned specs |

Not carried: `claude.yaml` (re-created by the template render); `validate-template.yaml`, `content.yaml`, `copier.yaml`, `template/`, `components/`, `distribution/`, `documentation/configuration-changelog.rst`, all other documentation pages, and the specs `configuration-management`, `hybrid-distribution`, and `path-compatibility`.

The table covers every path that the pinned `pyproject.toml`, `pyinstaller.spec`, and the three carried workflows reference; the remaining ones are rendered by the template at `v1.63.7` or generated under `.auxiliary/artifacts` and `.auxiliary/caches`.

**Sanctioned exceptions to byte-identical.**

1. *Test carve-out.* `tests/test_000_agentsmgr/test_210_antigravity.py` loses tests 213-215 and 218-224, their decorators, and the helpers `_render_antigravity_mcp_config`, `_assert_no_env_block`, `_render_exclude_patterns`, and `_shim_path`. Those tests read `template/.auxiliary/agents/mcp_config.json.jinja`, `copier.yaml`, and `distribution/per-project/general/scripts/mcp-discover-shim.py`; they stay in `agents-common` with the content they exercise. This repository keeps tests 210-212 (renderer registration, project symlinks, coder resolution) and 216-217 (support-script copy and retention of the ignore entry when deselected, against fixture-local distributions). The split was established by enumerating every call site of the four helpers at the pinned commit; a search for path expressions alone had missed tests 218-224.
2. *Documentation-only edits.* `sources/agentsmgr/README.md` and the root `README.rst` are updated to name the new home. No other file under `sources/agentsmgr` changes.

Both exceptions are recorded here so that a future diff does not read as drift.

### D4. Template adoption

- Render `gh:emcd/python-project-common` at `v1.63.7` with `--defaults`, the Python 3.12 baseline data file, and these answers: `project_name: python-agentsmgr`, `distribution_name: emcd-agents`, `package_name: agentsmgr`, `inject_foundations: true`, `enable_cli: true`, `enable_executables: true`, `include_data_resources: true`, `enable_publication: true`.
- Render into a scratch directory and then sync into this repository, so that the rendered tree can be diffed file by file before anything is committed and no package file is overwritten in place.
- The render also writes paths the package owns. Those are restored from the imported tip: `sources/agentsmgr/{__init__,__main__,cli,exceptions}.py`, `sources/agentsmgr/__/`, `tests/test_000_agentsmgr/{__,__init__,conftest,test_000_package,test_010_base}.py`, `README.rst`, `documentation/changelog.rst`, and `data/`.
- The Python template's answers file `.auxiliary/configuration/copier-answers.yaml` coexists with the agents overlay answers `.auxiliary/configuration/copier-answers--agents.yaml`.
- `.auxiliary/configuration/vulturefood.py` is rendered generically. The package's allowlist names that the render lacks (`GitSourceHandler`, `LocalSourceHandler`, `populate_instructions`) are appended outside the Copier-injected markers, as in `agents-common`; without them the vulture hook rejects the move.
- Moving to the latest template ref is a separate `copier update` change.

**Why the graft does not affect Copier.** A later `copier update` compares three trees: the template rendered at the recorded `_commit`, this repository's current index tree (`git write-tree`), and the template rendered at the new ref. It does not read this repository's commit history (Copier 9.19.1, `copier/_main.py`, `run_update` and `_apply_update`). The graft changes only the ancestry below the working tree, so it is invisible to that merge. A scratch probe on 2026-12-18 confirmed it: a destination whose history began with an imported root updated identically to a control destination without one.

**Why the graft comes first.** Adopting the template before the graft would make every template-owned file in the keep-set (`pyproject.toml`, `pyinstaller.spec`, `README.rst`, `documentation/changelog.rst`, the API pages, the three workflows, `.auxiliary/data`) an add/add conflict when the adoption commit is replayed onto the imported root. With the graft first, adoption is an ordinary commit that modifies existing files and adds new ones.

### D5. Spec split

Rule (Agents Owner): behavior owned by code moves; behavior owned by content and layout stays; shared mechanics get a scoped copy in each repository.

| Spec | This repository | `agents-common` |
|---|---|---|
| `cli-tooling` | moves whole; gains a "Managed-path exclusion" scenario | removed |
| `configuration-management` | none | stays whole |
| `hybrid-distribution` | none | stays whole |
| `multi-tool-support` | keeps "Multi-Tool Content Generation", rescoped to the engine | keeps "Multi-Tool Skill Distribution" and the content-layout scenario |
| `path-compatibility` | none | stays |
| `tag-based-releases` | package-scoped copy | narrowed to template tags and Copier pinning |

The `agents-common` side is the Agents Owner's change.

### D6. Versioning, tags, and release continuity

- `sources/agentsmgr/__init__.py` keeps `__version__ = '1.0a22'`. This repository's `v*` tags start at `v1.0a22`. The releaser strips a leading `v` from the tag and requires the remainder to equal `__version__`.
- `emcd-agents` continues monotonically on PyPI (`1.0a21` → `1.0a22`) with the same import name and console script.
- Distribution identity is verified from built metadata and from the upload wiring: `emcd-agents` as the distribution name, `agentsmgr` as the import package and console script. The pinned template renders the PyPI environment display URL with `{{ package_name }}` (`releaser.yaml.jinja`, `publish-pypi.environment.url`), so that URL ends in `agentsmgr`, as it does in `agents-common` today. It is a display link only; the move does not change it, and the observation goes to the Template Owner with the rendered diff.
- One release owner at a time. Cutover order:
  1. The move stack is merged here, after review and operator approval.
  2. `agents-common` switches the workflows that run the CLI from its local Hatch environment (`content.yaml`, `validate-template.yaml`) to an already-published compatible CLI (`>= 1.0a21`) and proves them green, before or atomically with removing the in-tree package (Agents Owner). Removing the package first would break both workflows.
  3. `agents-common` disables its `emcd-agents` release route (Agents Owner). The disablement is observed in the repository before the first `v*` tag is created here.
  4. The operator creates the GitHub repository and configures PyPI OIDC trust for it when we are ready to push publicly. Until then, iteration happens against the local bare repository at `~/Dropbox/Repositories/git/python-agentsmgr`, which is the current `origin`.
  5. A rehearsal run of the releaser on a non-tag ref whose tip is the reviewed move SHA, dispatched with `which-pypi: testpypi`, builds the wheel, sdist, docs, and all four executable legs and uploads only to TestPyPI. In the pinned template, GitHub release creation and artifact upload are tag-gated, so the rehearsal creates no GitHub release. It needs TestPyPI trust for the new repository (operator). If that trust is unavailable, the operator decides between configuring it and accepting a first-tag rehearsal; the decision is recorded, and the first production tag never silently becomes the rehearsal.
  6. `v1.0a22` is tagged here, and the releaser publishes the wheel, sdist, and standalone executables.
  7. `agents-common` CI resolves the CLI from PyPI. The floor today is `1.0a21`, which the antigravity content requires.
- Rollback: PyPI keeps `1.0a21` and earlier, and their standalone executables remain on `agents-common` releases. A bad `1.0a22` is superseded by a later release or yanked on PyPI, and downstream projects can pin the previous version.
- The Template Owner is looped in on the tag-line fork before the first tag.

### D7. Notebook migration

- Scope: `todos/agentsmgr`, `issues/agentsmgr`, the top-level `agentsmgr` todo, `ideas/agentsmgr`, and `artifacts/agentsmgr`, open and closed. Reviews, proposals, and coordination notes stay in `agents-common`.
- Mechanics: `tools.nb.move` cannot move across notebooks, and the Agents Owner confirmed that there is no supported cross-notebook move. Each note is recreated in this project's notebook at the mirrored path. Original creation timestamps and numeric ids are not preserved, and the index note records this. The migrated fields are the five that `nb show` exposes: kind, title as rendered (with its state marker), todo state, tags, and body. The body carries any `## Tasks` section with its checkbox states, and `nb tasks` reads that section, so body equality preserves task states. Copying and deleting are separate phases, because `nb delete` takes no expected revision.
- Phase 1, copy, with no deletions. Each item goes through a journaled sequence recorded in an append-only mapping note in this project's notebook; the last entry for an old selector is authoritative.
  1. Read the source with `show` and record its five fields and body fingerprint.
  2. Append an `intent` entry before creating anything: old selector, kind, intended folder, creation title, and source fingerprint. The creation title is the exact string creation will pass: a note's rendered title as given, a todo's rendered title without its leading state marker. It does not change when the state is set later, so it is the stable identity of the destination. When the creation title is null, the source body fingerprint is added to the identity, because notes in one folder can share a null title.
  3. Look for an existing destination by that identity: notes in the intended folder whose kind matches and whose creation title (rendered title for a note, rendered title without the leading state marker for a todo) equals the intent's, with the body fingerprint compared as well when the creation title is null. With zero matches, create. With exactly one match, read it: if all five fields equal the source snapshot, adopt it; otherwise mark the item `conflict`. With more than one match, mark the item `conflict`. An existing note is never overwritten and never duplicated, and an unfinished copy is not recovered automatically; a `conflict` leaves the source in place and is reported.
  4. If none exists, create it: `add` for a note, `todo` for a todo, then set the state, then repair the body to the exact source body with a fingerprint-guarded `replace_note_body` when the created body differs from the snapshot.
  5. Read the destination back with `show`, compare all five fields with the snapshot, rendered title and state included, and append a `copied` entry with the new selector as read back and the destination fingerprint. `replace_note_body` repairs only the body; a mismatch in title, tags, kind, or state is not repaired in place and becomes a `conflict`.
- Resumability: the journal is durable. A retry sends an `intent` entry through step 3, which tells an exact prior copy (adopt) from any other note (conflict). Because the identity does not depend on the state, a todo that was created but not yet set to its final state is still found by the retry, and an interruption between creation and the `copied` entry cannot produce a duplicate.
- Gate. The originals are not deleted in Phase 1. Once Phase 1 is complete, the index note is written in `agents-common` under `coordination/general`, mapping old selectors to new ones and marking any item left in `conflict`.
- Phase 2, guarded cleanup, separately authorized. It runs only after the Agents Owner has confirmed that the agentsmgr lane is quiescent. For each `copied` item: re-read the source and the destination, and compare all five fields at both ends with the snapshot; delete the source only when both ends match. Any mismatch, or a destination that cannot be read, preserves the original and marks the item `deferred` with the differing fields named. This catches a source-only metadata change and an edited destination, which a body fingerprint alone would miss. The check and the delete are still not atomic, so the quiescence confirmation remains the closing gate; if it cannot be given, or at any doubt, the migration stays copy-only and the originals remain as mapped entries of the index note.
- `agents-common:todos/agentsmgr/15` becomes the tracking anchor for this proposal in this project's notebook.
- Plan, Gate, Apply: the plan is the manifest (old selector, kind, title, state, tags, body fingerprint), bound to the source snapshot. The journal is the durable record of what was applied. Outcomes are read back per item, and count and spot-read are final checks on top of the per-item gate.

### D8. Repository name and lifetime

`python-agentsmgr` is kept. It matches the fleet's `python-*` convention for Python packages, and a Rust rewrite, if approved, would get its own repository. The Advisor's condition for a language-neutral home is that this repository is expected to outlive the Python implementation; the operator's stated model is the opposite. Renaming is cheap only before the first push.

### D9. Golden fixtures (deferred)

The Advisor recommended capturing portable black-box and golden fixtures from the current executable. That is a separate follow-up change in this repository, so that the split stays a behavior-preserving move. This change records the pinned source commit and version (`e53e025`, `1.0a22`) so that the fixtures can be regenerated against a pinned build.

## Risks / Trade-offs

- **Imported hashes differ from `agents-common`** → Record the source pin and the root and tip mapping; `agents-common` remains the reference for its own hashes.
- **The graft replays the scaffold and proposal commits after Tier-1 approval** → Record `git range-diff` equivalence and fresh validation, and report the new tip to the reviewer before implementation continues.
- **The replayed stack is unrelated to the pre-graft `master`** → D1 step 6 replaces the local base by compare-and-swap on the expected old ref, with the pre-graft refs preserved and the operator's authorization required.
- **The keep-set misses a dependency** → D1 compares kept paths byte for byte, the D2 test run fails on any missing path, and every call site of a helper that reads outside the repository is enumerated by symbol at the pinned commit. A search for path expressions alone missed tests 218-224.
- **The template render overwrites package-owned files** → Render in a scratch directory, restore package-owned paths from the imported tip, and repeat the byte-identical check after adoption.
- **Both repositories could publish `emcd-agents`** → Cutover order D6: no `v*` tag here before the `agents-common` route is observed disabled, and the old content and template workflows prove on a published CLI before the in-tree package is removed.
- **Notebook migration loses timestamps and numeric ids** → Recorded in the index note; content, tags, state, and tasks are verified by read-back.
- **The docs build depends on pages that stay in `agents-common`** → `docsgen` is part of acceptance, and documentation is trimmed to what the build needs.

## Migration Plan

1. Operator pre-review of this proposal, then Tier-1 review at Reviewer General.
2. Move stack (D2), reviewed as a stack.
3. Notebook migration (D7).
4. Cutover (D6), with the operator's approval for any push or publish.

Remotes: iteration happens against the local bare repository at `~/Dropbox/Repositories/git/python-agentsmgr`, which is the current `origin`. The operator creates the GitHub repository, which has branch protection, when we are ready to push publicly. Nothing is pushed while a review is in progress, and any push or force push needs the operator's approval.

## Open Questions

- Template Owner sanity check of the rendered diff before the first move commit, with the environment display URL observation from D6. (Template Owner, offered)
