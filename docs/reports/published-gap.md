# Published site versus `main`: measured gap

Date: 2026-12-10, measured between 22:46Z and 22:49Z. The live site is
the GitHub Pages site built from the `docs/` folder of one commit.
This report measures which commit the published site serves, and
whether it lags `main`. Nothing was corrected and the workflow was not
touched.

## Method

1. The deployments list of the `github-pages` environment was read from
   the GitHub API: each deployment record carries the commit (SHA) that
   produced it and its creation time.
2. The deploy job conclusion of every recent run was read from the
   check-runs API, because a deployment record is created when the
   deployment starts, not when it succeeds.
3. The live site was compared byte for byte with the committed files:
   every file under `docs/` at a candidate commit was fetched from
   `https://avvohacker.github.io/telecom-scope3-transition/` and its
   content hash compared with the git blob hash of that commit.
4. Three text elements that changed after that commit were checked on
   the live pages by name.

## What happened, in order

- `1ffb24f` (“Check that named factors print their values”, pushed
  22:44:29Z): its run created deployment 8456411074 at 22:46:12Z, but
  its `deploy` job concluded `cancelled` at 22:46:26Z — cancelled by
  the next push, as recorded in `docs/reports/ci-cancellation.md`. At
  the moment of the first live reads (22:48Z, index
  `last-modified: 22:46:21 GMT`), all 174 files under `docs/` on the
  live site were byte-identical to `1ffb24f`, and the one file that
  differs between `30e6db1` and `1ffb24f`
  (`docs/reports/table-prose-coherence.md`) already matched `1ffb24f`.
  Despite the cancelled job, the artifact of `1ffb24f` is what the site
  served at that moment: the deployment step had started, and GitHub
  Pages published that artifact. The cancellation killed the job
  record, not the publication.
- `bb6f9b2` (“Document why CI runs rarely finish”, pushed 22:46:40Z):
  its `build` and `deploy` jobs concluded `cancelled` (22:47:31Z and
  22:47:32Z) by the push of `9b274d0`. No deployment record exists for
  `bb6f9b2`, and its new file `docs/reports/ci-cancellation.md`
  answered 404 on the live site at the first checks.
- `9b274d0` (“Record cancelled deploy of 1ffb24f”, the head of `main`
  while this report was written): no push followed it, so its run was
  never cancelled. Its `deploy` job concluded `success` at 22:48:58Z.
  From that moment the live site serves `9b274d0`: the index
  `last-modified` moved to 22:48:52 GMT, and the live
  `reports/ci-cancellation.md` became byte-identical to the committed
  file at `9b274d0`.

## Three text elements, checked on the live site

| Element | Changed in | On the live site |
|---|---|---|
| `## Factor gaps: formulas that multiply by a factor with no value printed` (line 5 of `docs/reports/table-prose-coherence.md`) | `1ffb24f` | Present — the live file contains the heading and is identical to the committed file. |
| `Can the deploy stop halfway?` (section 3 of `docs/reports/ci-cancellation.md`) | `bb6f9b2` (then edited by `9b274d0`) | 404 until 22:48:58Z; present after the deploy of `9b274d0`. The count of matches on the live file is 1. |
| `one run after the 30 counted above` (section 3 of `docs/reports/ci-cancellation.md`) | `9b274d0` | Present after 22:48:58Z; the live file is byte-identical to `main`. |

No HTML page changed between `1ffb24f` and `main`
(`git diff 1ffb24f..main -- docs/` touches only
`docs/reports/ci-cancellation.md`), so the human-readable pages were
identical in both versions; the gap concerned the report files served
under `reports/`.

## The gap, at each reading

| Reading time | Deployed SHA | `main` SHA | Commits behind | Missing content |
|---|---|---|---|---|
| 22:46Z–22:48Z | `1ffb24f` | `9b274d0` | 2 (`bb6f9b2`, `9b274d0`) | `docs/reports/ci-cancellation.md` (404 live); no HTML page differed |
| 22:49Z | `9b274d0` | `9b274d0` | 0 | Nothing under `docs/`: index, gaps, findings, verification, numbers-coverage, numbers and corpus pages byte-identical to `main`; both report files byte-identical to `main` |

At the first reading the gap was **not zero**: the site served
`1ffb24f` while `main` was two commits ahead, and the new CI report
was missing from the site. By the last reading the gap is **zero**,
verified by byte comparison of the live files against `main` and by
the `success` conclusion of the deploy job of `9b274d0` at 22:48:58Z.

Note on what “deployed” proves: a cancelled `deploy` job did not stop
`1ffb24f` from being served, because the deployment had already
started publishing its artifact when the cancellation landed. The
converse also happened: `bb6f9b2` created no deployment at all before
its cancellation, so nothing of it was served until `9b274d0`
deployed. Whether a cancelled deploy publishes depends on the exact
second the next push arrives, which is the defect described in
`docs/reports/ci-cancellation.md`; this report does not change it.
