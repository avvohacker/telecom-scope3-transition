# Pinned declared counts: how to update an expected value

Date: 2026-12-10.

`tests/test_declared_counts.py` pins the numbers the project declares in
`README.md`, `docs/numbers-coverage.html`, `docs/sources.html`,
`docs/reports/verify-sources.md` and `dist/manifest.json`. Each value is read
from the file that produces it — the ledger register
(`docs/numbers/ledgers.json` and the 17 ledgers it names), the coverage rows
built from `corpus/` and that register, the manifest, and the source cards
under `sources/` — and compared with one expected value in `EXPECTED` in the
test. When a value changes, the failure message names the number, the file it
was read from, and the expected and actual values.

To update an expected value:

1. Read the failure message and find which number changed, and in which file.
2. Check the cause by hand against the files: a new or removed ledger row, a
   new quantity in a chapter, a new chapter, a new source card, or a rebuilt
   corpus. The change must be one you can state in one sentence.
3. Make the underlying change deliberately, regenerate the page or manifest
   from its producer, and only then set the new value in `EXPECTED`.

Updating a value only to make the test pass is an error. The test exists so
that a regeneration cannot change a declared number unnoticed; a value changed
without a checked cause defeats it. If you cannot state the cause, do not
update the value: revert the file that changed instead.
