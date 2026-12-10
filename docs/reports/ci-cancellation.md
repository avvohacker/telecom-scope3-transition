# CI cancellation: why runs of `main` rarely finish

Date: 2026-12-10. Read from `.github/workflows/pages.yml` and from the
GitHub Actions run history of this repository (branch `main`, last 30
runs). No workflow file was changed by this report; the fix is a
proposal for the owner.

CI means continuous integration: the automatic build, test and deploy
jobs GitHub runs on every push.

## 1. What the configuration says

At the top of `.github/workflows/pages.yml` (lines 12–16):

```yaml
# Keep a pull-request run from cancelling a deployment of main.
concurrency:
  group: pages-${{ github.event_name }}-${{ github.ref }}
  cancel-in-progress: true
```

- `concurrency` is the GitHub Actions setting that allows only one run
  at a time inside a group. Runs in the same group queue or cancel each
  other.
- `cancel-in-progress: true` means: when a new run enters the group,
  GitHub cancels the run that is still running in that group.
- The group is `pages-<event>-<ref>`. For a push to `main` it is
  `pages-push-refs/heads/main`. It is **per branch (per ref), not per
  commit**: every push to `main` enters the same group and cancels the
  previous push's run, whatever the commit is.

The jobs, and how long each takes when it finishes: `validate`,
`test-python`, `test-node` about 30–60 seconds; `build` and `deploy`
shortly after; `verify-sources` about 6 minutes (it re-checks the
publisher addresses of the source register, four blocks with a
15-second wait per request; its timeout is 20 minutes). `verify-sources`
never blocks `build` (`needs` of `build` is only validate, test-python,
test-node), so the site deploys without waiting for it.

## 2. What the run history shows

Last 30 runs on `main` (push events):

| Run conclusion | Count |
|---|---:|
| `success` | 24 |
| `cancelled` | 5 |
| still running at read time | 1 |

All 5 cancellations cancelled exactly one job: `verify-sources`. In all
5 runs `validate`, `test-python`, `test-node`, `build` and `deploy`
concluded `success` before the cancellation. No job other than
`verify-sources` was ever cancelled in these 30 runs.

The pattern in time is exact. Each cancelled run was cancelled by the
next push, while `verify-sources` was still running:

| Commit | Run created | `verify-sources` | Next push that cancelled it |
|---|---|---|---|
| `3e67985` | 22:13:57Z | 22:14:00Z → cancelled 22:18:31Z | `02bb227` at 22:18:14Z |
| `02bb227` | 22:18:14Z | 22:18:34Z → cancelled 22:23:08Z | `c11326e` at 22:22:50Z |
| `88e8a4f` | 22:29:43Z | 22:29:46Z → cancelled 22:36:12Z | `3eb495a` at 22:35:54Z |
| `3eb495a` | 22:35:54Z | 22:36:14Z → cancelled 22:41:39Z | `30e6db1` at 22:41:23Z |
| `30e6db1` | 22:41:23Z | 22:41:42Z → cancelled 22:44:40Z | `1ffb24f` at 22:44:29Z |

When pushes were spaced more than about 7 minutes apart, runs finished
`success` with `verify-sources` green (for example `c11326e`,
22:22:50Z → 22:28:55Z, all six jobs `success`). Cancellation is
therefore not a timeout (every cancelled `verify-sources` died well
before its 20-minute limit) and not a failure: it is the
`cancel-in-progress: true` rule acting on a per-branch group.

After 18:00Z today, pushes came faster than `verify-sources` runs
(about 6 minutes), so every rapid follow-up push cancelled the previous
run. In the evening burst (22:13Z–22:44Z) 5 of 6 pushes produced a
`cancelled` run; only `c11326e`, followed by a slower next push,
finished green.

## 3. Concrete consequences, read from the runs

- **Which job is interrupted:** only `verify-sources`, every time. It is
  the long job (about 6 minutes) and it runs in parallel with the short
  jobs, so a fast next push always catches it still running.
- **Can the deploy stop halfway?** In these 30 runs, no: `deploy`
  concluded `success` in every run, including all 5 cancelled ones,
  because `deploy` finishes about a minute after the tests, long before
  `verify-sources` ends. The site was deployed for every cancelled
  commit. The risk is latent, not observed: `deploy` sits in the same
  run, so a push that arrives during the roughly one minute between
  `build` and `deploy` finishing would cancel the run mid-deploy. That
  window is small but real, and back-to-back pushes are exactly the
  working pattern that hits it. GitHub Pages itself deploys atomically
  once the deployment step starts, so a cancellation there would leave
  the previous site version live, not a half-copied site; what would be
  lost is the deployment of the newer commit, silently.
- **Does today's last pushed commit have a finished green run?** No.
  `1ffb24f` (22:44:29Z) was still `in_progress` when the history was
  read, and its `verify-sources` had not concluded. By the pattern
  above, the next push within about 6 minutes will cancel it; if no
  push comes, it will finish green in about 6 minutes. Its outcome
  depends on the next push, not on the commit.

## 4. Proposed minimal fix (not applied)

Two options. Both keep the comment's intent (a pull-request run must
not cancel a deployment of `main`); the group already separates events,
so that intent is preserved either way.

### Option A — group per commit (recommended)

Replace lines 14–16 with:

```yaml
concurrency:
  group: pages-${{ github.event_name }}-${{ github.ref }}-${{ github.sha }}
  cancel-in-progress: true
```

`github.sha` is the commit of the run. Every commit gets its own group,
so a new push never cancels the previous run; `cancel-in-progress`
then only matters for a manual re-run of the same commit.

- Cost: two pushes close together run two full pipelines in parallel.
  `verify-sources` then runs twice in parallel; its publisher checks
  use a 15-second wait per request per run, so parallel runs double the
  request rate against those publishers for a few minutes. Minutes are
  billed per job-minute; test jobs are short, `verify-sources` is the
  only long one. Worst case cost is one extra cancelled-nothing pipeline
  of about 7 minutes per rapid follow-up push.
- Effect: every pushed commit reaches a conclusion (`success` or a real
  failure), and the deploy of each commit is never cancelled by a later
  push.

### Option B — keep the per-branch group, do not cancel in progress

Replace line 16 with:

```yaml
  cancel-in-progress: false
```

Runs in the group then queue instead of cancelling: the new run waits
for the running one to finish.

- Cost: latency. A push made during a running pipeline waits up to
  about 6 minutes (`verify-sources`) before its own run even starts,
  and the site update from that push lands minutes later than the push.
  With several rapid pushes the queue grows: each run still executes
  fully, in order, so the last commit's deploy can be delayed by every
  queued run ahead of it. Slower feedback on the test jobs too, since
  the whole run queues as one unit.
- Effect: no run is ever cancelled by a later push; commits deploy in
  push order. The queue is the price.

A narrower variant of B exists and is not recommended here: GitHub
Actions does not allow `cancel-in-progress: false` for a single job
inside a run — `concurrency` is a run-level (or workflow-level) setting,
so protecting only `deploy` would require splitting `deploy` into its
own workflow. That is more files and more moving parts for the same
result Option A reaches in one line.

Recommendation: Option A. It is one line, it changes nothing else, and
its only cost is parallel minutes for rapid follow-up pushes — the
exact pushes that today lose their `verify-sources` conclusion. If
publisher rate limits are a concern, Option B is the safe choice at the
price of deploy latency.

## 5. Real state of the last two runs at read time

- `30e6db1` (run created 22:41:23Z): concluded `cancelled` at 22:44:40Z,
  `verify-sources` cancelled by the push of `1ffb24f`; `validate`,
  `test-python`, `test-node`, `build`, `deploy` all `success`.
- `1ffb24f` (run created 22:44:29Z): `in_progress` at read time;
  `test-python` already `success`, `verify-sources` running, `build`
  and `deploy` not yet started. No green conclusion exists for this
  commit yet; one will exist only if no new push cancels it within
  about 6 minutes of 22:44:29Z.
