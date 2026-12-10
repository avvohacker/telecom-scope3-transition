# Ledger value check — mutation proof (2026-12-10)

The check was run on a copy of the repository, not on the repository data:
`/tmp/ledger-mutation`. Two real rows were changed by ten times in
`docs/numbers/company-data-cards.json`:

| Row | Card | Value before | Value after (10×) |
|---|---|---:|---:|
| dt-01 | dt-ar-2024 | 10,141,734 | 101,417,340 |
| tef-01 | telefonica-ar-2023 | 1,036,537 | 10,365,370 |

Both rows were `ok` before the change. After the change:

| Row | Verdict | Detail |
|---|---|---|
| dt-01 | mismatch | value 101417340.0 not found in page 135 |
| tef-01 | mismatch | value 10365370.0 not found in page 113 |

Run of the copy:

```text
rows: 75
ok: 47
mismatch: 22
not-locatable: 5
never-verified: 1
cards with a value reading: 25 of 94
```

The unmodified repository still has 49 `ok`, 20 `mismatch`, 5
`not-locatable` and 1 `never-verified`, and 26 of 94 cards with a value
reading. The tenfold change is caught on both rows.
