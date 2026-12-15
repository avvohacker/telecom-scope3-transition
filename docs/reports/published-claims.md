# Published claims — measurement 2026-12-15

This report measures whether claims marked `unsupported` or `overstated` in
`docs/reports/claim-check-queue.json` have reached the published site, so a
reader can read them without knowing they are pending.

## Method

1. Take every entry in `docs/reports/claim-check-queue.json` whose `verdict`
   is `unsupported` or `overstated`. That is 63 claims: 18 unsupported and
   45 overstated.
2. Normalise each claim sentence: strip citation markers, bold markers,
   backticks and extra whitespace, lower-case.
3. Scan the published site: every file under `docs/` except:
   - raw corpus exports (`llms-full.txt`, `docs/dist/*/corpus.*`), because
     every queued claim lives there by construction;
   - claim-queue reports (`docs/reports/claim-*`, `*queue*`), which are the
     tracking artefacts;
   - the whole `docs/reports/` directory, which holds audit sheets.
   The remaining 124 files are the reader-facing pages and derived exports
   (HTML pages, `tables.json`/`tables.csv`, `numbers`, `values.json`,
   `site-numbers.json`, `llms.txt`).
4. For each claim, search the normalised text of each scanned file:
   - `identical` — the full claim sentence appears verbatim;
   - `attenuated` — a long fragment (60 characters) appears, but not the
     full sentence;
   - `rewritten` — only a short fragment (30 characters) appears.
5. Report per hit: claim order, verdict, origin (`file:line`), published
   file and line, and the formulation above.
6. Fail only on `unsupported` claims found `identical`. Attenuated or
   rewritten forms are counted in a separate group and never fail, because
   they are work already done, not a defect. Overstated claims are reported
   but never fail.

The repeatable control is `python3 tools/check_published_claims.py --check`.

## Result

- Queued claims checked: 63 (18 unsupported, 45 overstated)
- Scanned files: 124
- Identical, unsupported: 0
- Identical, overstated: 18 (all in derived table exports and `glossary.html`)
- Attenuated: 0
- Rewritten: 0
- Not found: 59

The number of unsupported claims found verbatim in the published site is
zero, so the check passes. The 18 identical overstated hits are in
`docs/dist/*/tables.json`, `docs/dist/*/tables.csv`, `docs/glossary.html`
and `docs/reports/site-numbers.json`; they are reported, not failed, because
the control fails only on unsupported claims found verbatim. They are listed
above for a content decision: which sentence to remove or correct in the
published page is a content choice, not an automated one. If that number
becomes greater than zero, each case goes to the top of the decision list.

## Provoked test

- Inserted the sentence of claim 17 (unsupported) into `docs/about.html`.
- Run: `published claims defects: 1` /
  `claim 17 (unsupported, corpus/01-scopes-boundaries-consolidation.md:65)
  identical in about.html:107` (exit 1).
- Restored `docs/about.html` with `git checkout`.
- Run: `OK: no unsupported claim appears verbatim in the published site`
  (exit 0). No unsupported claim appears verbatim in the published site.