# What `.verify/` is, and what the decision about it turns on

*Measured on 2026-12-12 at `main` = `02638fd`. This report records evidence. It
recommends one reading and states plainly that the choice is the owner's. It runs
neither of the two commands at the end.*

## Size and count at HEAD

| Measure | Value |
|---|---:|
| Files tracked under `.verify/` | 3,900 |
| Files tracked in the whole repository | 4,385 |
| Share of the tracked files | 88.9% |
| Bytes under `.verify/` at HEAD (sum of the blob sizes in `git ls-tree -r -l`) | 884,677,384 (843.7 MiB) |
| Files of `.verify/` present in this workspace | 310 |

The `git ls-tree` figure is the size of the stored content, not the size of a
working copy. `du -sh .verify` here prints 694 MB, because this workspace holds
only part of the directory.

## What it contains

By extension, over the 3,900 tracked files: `.py` 2,737, `.pyi` 283, `.txt` 174,
`.h` 118, `.pdf` 105, `.f90` 62, `.so` 38, `.png` 32, `.csv` 30, `.onnx` 20,
`.md` 17, and 17 sets of the four files a Python package installation writes
(`WHEEL`, `RECORD`, `METADATA`, `INSTALLER`).

By area:

| Area | Files | Bytes |
|---|---:|---:|
| `.verify/venv/` | 2,771 | 263,810,976 |
| `.verify/ops/.venv/` | 839 | 63,141,352 |
| `.verify/text/` (extracted source text, page by page) | 52 | 27,138,842 |
| `.verify/sources/` (held PDFs of cited documents) | 31 | 144,129,652 |
| everything else: PDFs in ad-hoc folders (`lotto8`, `ten`, `l7`, `l6`, `cdp`, …), one-off scripts, logs, screenshots | 207 | 386,456,562 |
| **Total** | **3,900** | **884,677,384** |

The 105 PDFs alone are 531,908,717 bytes, 60.1% of the directory. The two
virtual environments are 3,610 files, 92.6% of the file count and 327.0 MB.

The first commit that added the directory is `cfa0e98` (2026-12-07, "Process
bibliography source cards: … PDF downloaded …"), the last is `a2ebc64`
(2026-12-10, "Pin the OCR stack and guard the ledger OCR counts"), and 18 commits
touched it in between.

## Is it a Python virtual environment?

Yes: two of them.

- `.verify/venv` and `.verify/ops/.venv` each carry a `pyvenv.cfg` with
  `version = 3.12.3` and `include-system-site-packages = false`.
- 3,559 of the tracked files sit under a `site-packages/` directory, and 165
  `*.dist-info/` directories record installed packages.
- Both `pyvenv.cfg` files record the command that made them, and that command
  names another chat workspace, not this one:
  `command = /usr/bin/python3 -m venv /workspace/chats/141e1a9336b9224fa1aada0f/.verify/venv`.

## Do the project's own scripts create it, or only use it?

They use it; they do not create it.

- Nine references in `tools/`: `verify_values.py` (reads `.verify/text`),
  `verify_ledger_values.py` (reads `.verify/text` and `.verify/text/ocr`),
  `build_verification_summary.py` (reads `.verify/text`, one spreadsheet path),
  `ocr_image_pages.py` (writes OCR text into `.verify/text/ocr/`, its documented
  default output), `check_site_numbers.py` (names it in a message).
- The workflow reads it in two steps: `python3 tools/verify_values.py
  --text-dir .verify/text --check`, and the ledger OCR check, which needs
  `ok-ocr: 7` and `mismatch-ocr: 0` from the texts in `.verify/text/ocr/`.
- `python3 -m venv` appears nowhere in the repository outside `.verify/` itself
  (searched 2026-12-12). No script, no workflow step and no README instruction
  creates these environments.
- The only dependency command in the repository is the one `requirements.txt`
  documents: `pip install -r requirements.txt`. The workflow runs it into the
  runner's Python, not into `.verify/venv`.

Two earlier reports already recorded the situation:
`docs/reports/clean-clone-reproduction.md` ("`.verify/` (852 MB, 3,898 tracked
files, including the 50 extracted source texts and two committed virtual
environments)") and `docs/sources/audit-b6b104d.md` ("`.verify/` is tracked in
Git and contains 3,590 files of a Python virtual environment").

## Can a fresh clone rebuild it, and with which command?

No, not the directory.

- **The two environments:** no repository command creates them, and no rebuild
  reproduces them byte for byte, because `pyvenv.cfg`, the `bin/` shims and the
  recorded paths are machine-specific. The packages themselves can be installed
  again with the command the repository already documents:
  `pip install -r requirements.txt`.
- **The 105 PDFs:** no. They are downloads from publisher sites, and the scripts
  that fetched them are one-off files inside `.verify/` (`lotto8`, `ten`, `l7`,
  …), not maintained tools.
- **The 52 texts:** no committed tool extracts plain text from a PDF. The only
  committed extractor, `tools/ocr_image_pages.py`, writes OCR text into
  `.verify/text/ocr/`, and the two files it produced are the ones the workflow
  reads.

## What the evidence supports

This is a recommendation; the decision is not mine.

**`.verify/` is a working environment that was committed by accident.** Three
points support it: 92.6% of its files are two Python virtual environments that
no tool, test or workflow opens; the `pyvenv.cfg` of both names a chat workspace
that is not this repository, which is how a scratch directory gets committed;
and nothing in the repository creates the directory, while the project's own
tools only read from it or add a text file to it.

One part of the directory is not scratch, and that is what makes an untrack of
the whole directory unsafe as it stands: the workflow reads `.verify/text/` (52
files, 27.1 MB), including the two OCR texts, and fails the ledger OCR step if
they are gone, because the seven OCR rows would flip to `mismatch-ocr`. So the
evidence says: the environments are the accident; the texts and the held PDFs
are a working record that two checks depend on, and they sit there by accident
too.

The guard described below makes the two paths safe to take in either direction:
it fails only while the deletion is staged, so it stops a habit, not the owner's
decision. After an authorised untrack commit, HEAD no longer tracks those paths
and the guard passes.

## The two paths to the decision

Keep it tracked, and restore the whole directory from HEAD in a fresh workspace:

```
git restore --source=HEAD --worktree -- .verify
```

Untrack it and ignore it, while the history keeps every file:

```
git rm -r --cached .verify && printf '.verify/\n' >> .gitignore
```

Neither command was run. The second one leaves the working files in place, and
the files stay in the history: `git show <commit>:<path>` still returns them.

## The guard added on 2026-12-12

`tools/check_verify_deletions.py` fails when a staged change deletes a file that
HEAD still tracks under `.verify/`. It reads the index (`git diff --cached
--name-status --diff-filter=D -- .verify/`) and the HEAD tree (`git ls-tree -r
--name-only HEAD -- .verify/`), and it never opens a file in the working tree, so
a workspace that holds part of the directory does not trip it. A rename is not a
deletion.

It is wired into the local suite runner `.verify/run-suite.sh` as the step
`staged .verify deletions`. That runner is a local helper and is not tracked in
the repository, so the wiring does not travel with a clone; the guard itself is
tracked, and `tests/test_check_verify_deletions.py` covers the parsing, the HEAD
filter and the wiring (that last test skips where the runner is absent). Seen to fail on purpose, on one staged deletion:

```
.verify/0001-fix.patch: staged for deletion and still tracked by HEAD
FAIL: 1 staged deletion(s) under .verify/; HEAD tracks 3900 files there and this turn keeps them. Unstage the deletion with: git reset -- .verify/
exit=1
```

and seen to pass once the deletion was unstaged:

```
OK: no staged deletion under .verify/; HEAD tracks 3900 files there.
exit=0
```

The guard runs in the local suite and not in the workflow, because a workflow
checkout has no index change to inspect: the deletion would already be in the
commit it checks out.
