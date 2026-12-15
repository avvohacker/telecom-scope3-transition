OK: every citation is covered by a row in the coverage register (344 citations)
CHECK: coverage register — exit 0 — 3s
OK: every row with an outcome carries its proof (16 rows)
CHECK: coverage proof — exit 0 — 0s
OK: every recorded verdict carries its proof (272 rows)
CHECK: claim-queue proof — exit 0 — 0s
OK: verification guide agrees with the repository and check_all.sh
CHECK: verification guide audit — exit 0 — 0s
OK: how-to-verify.html is up to date
CHECK: verify page up to date — exit 0 — 0s
OK: every report and tool named on the verification page exists
CHECK: verify page contents — exit 0 — 0s
OK: verification page matches the committed external-check status (date 2026-12-15, run id 49458415961)
CHECK: external status — exit 0 — 0s
OK: source access status report matches the committed state (14 sources)
CHECK: source access status — exit 0 — 3s
OK: source claim census matches the corpus (3 cited, 5 not cited)
CHECK: source claim census — exit 0 — 0s
OK: signature sheet matches the value/OCR sentences (40)
OK: signature sheet verified against corpus (40), pending (0)
OK: proposal sheet matches the review page and corpus (43)
CHECK: signature sheet vs corpus — exit 0 — 2s
..............................................................ssssF........s.........................................................................................................................................................................................................................................................................................................................................
======================================================================
FAIL: test_the_tool_runs_clean_on_the_repository (test_check_pdf_fingerprints.PdfFingerprintsGuardianTest.test_the_tool_runs_clean_on_the_repository)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "/home/runner/work/telecom-scope3-transition/telecom-scope3-transition/tests/test_check_pdf_fingerprints.py", line 20, in test_the_tool_runs_clean_on_the_repository
    self.assertEqual(run.returncode, 0, run.stdout + run.stderr)
AssertionError: 1 != 0 : pymupdf (fitz) is required: No module named 'fitz'


----------------------------------------------------------------------
Ran 405 tests in 12.860s

FAILED (failures=1, skipped=5)
OK: every citation resolves and all 2 bibliography keys are cited
orphan-key: corpus/fixture.md:15: [GHGP-XX, p. 1] names key 'GHGP-XX', which is not in corpus/reference/bibliography.md
FAIL: 1 orphan citation(s), 0 unused key(s), 0 other problem(s); the bibliography has 2 entries
OK: 25 documents, 141 listed keys; every listed key is registered and resolves to a card, every cited key is in its list, 0 unused key(s) reported.
85 Markdown tables: 22 source tables feed 12 exports; 63 tables are outside the export (9 named in scope.excluded, 54 covered by the wildcard).
Total rows: 0 in 0 tables reconciled against declared component rows across 0 numeric columns; 85 tables have no total row and are declared exempt from the sum check.
CHECK: Python unit tests — exit 1 — 15s
