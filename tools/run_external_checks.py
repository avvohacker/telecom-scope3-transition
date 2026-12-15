#!/usr/bin/env python3
"""Run the repository's external checks and record their outcome.

This is the single entry point used by `check_all_external.sh` and by the
`external-checks` GitHub Actions workflow. It runs each check of the second
family, records the date, the run id and one result per check in
`docs/reports/external-checks-status.json`, and exits with status 1 when at
least one check failed.

Usage:
    python3 tools/run_external_checks.py
    python3 tools/run_external_checks.py --run-id 12345
    python3 tools/run_external_checks.py --output docs/reports/external-checks-status.json
"""
from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_OUTPUT = ROOT / "docs" / "reports" / "external-checks-status.json"

# The checks that actually run in this family. Each entry: (name, command list).
# Keep this list in sync with check_all_external.sh.
CHECKS = [
    ("check_pdf_fingerprints",
     ["python3", "tools/check_pdf_fingerprints.py", "--check"]),
    ("check_web_fingerprints",
     ["python3", "tools/check_web_fingerprints.py", "--check"]),
    ("verify_sources",
     ["python3", "tools/verify_sources.py"]),
    ("verify_ledger_values",
     ["python3", "tools/verify_ledger_values.py", "--text-dir", ".verify/text"]),
    ("verify_values",
     ["python3", "tools/verify_values.py", "--text-dir", ".verify/text"]),
    ("check_quote_fidelity",
     ["python3", "tools/check_quote_fidelity.py", "--check"]),
    ("check_locator_plausibility",
     ["python3", "tools/check_locator_plausibility.py", "--check"]),
]

# Checks that cannot run in CI, with the reason. Recorded in the status file
# and in the guide so the run's count is honest.
NOT_EXECUTABLE_IN_CI = [
    ("build_pdf_fingerprints",
     "needs every held PDF to match its declared SHA-256; six do not, so it "
     "cannot pass on a clean checkout (CI included)."),
    ("build_web_fingerprints",
     "needs .web-archive/, which is gitignored and never shipped; CI has no "
     "local web archive."),
    ("pdf_text_fingerprint",
     "needs a reader-chosen held PDF (single-document command); not a batch "
     "control."),
    ("web_source_archive",
     "needs a reader-chosen URL and a writable .web-archive/ (single-document "
     "command); not a batch control."),
    ("verify_sources (chunked)",
     "the --chunk-size/--chunk-index split is only used to spread a run across "
     "machines; it is not a separate check."),
]


def run_one(name, command):
    started = time.time()
    try:
        proc = subprocess.run(command, cwd=str(ROOT), capture_output=True,
                              text=True, timeout=1800)
        exit_code = proc.returncode
        stdout = proc.stdout or ""
        stderr = proc.stderr or ""
    except subprocess.TimeoutExpired:
        exit_code = 124
        stdout = ""
        stderr = "timeout"
    duration = round(time.time() - started, 1)
    # Pull a short detail from the output: last non-empty line, or a count line.
    detail = ""
    for line in (stdout + "\n" + stderr).splitlines():
        line = line.strip()
        if line:
            detail = line
    if exit_code == 0:
        status = "pass"
    else:
        status = "fail"
    return {
        "name": name,
        "command": " ".join(command),
        "status": status,
        "exit_code": exit_code,
        "duration_seconds": duration,
        "detail": detail[:240],
    }


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run-id", default=os.environ.get("GITHUB_RUN_ID"),
                        help="CI run id (default: $GITHUB_RUN_ID or 'local')")
    parser.add_argument("--output", default=str(DEFAULT_OUTPUT),
                        help="where to write the status file")
    args = parser.parse_args(argv)

    run_id = args.run_id or "local"
    date = datetime.now(timezone.utc).date().isoformat()

    results = []
    any_failed = False
    for name, command in CHECKS:
        print("== %s ==" % name, flush=True)
        result = run_one(name, command)
        results.append(result)
        print("   %s (%.1fs) exit=%d" % (result["status"], result["duration_seconds"],
                                          result["exit_code"]), flush=True)
        if result["status"] != "pass":
            any_failed = True

    status = {
        "date": date,
        "run_id": run_id,
        "workflow": "external-checks",
        "checks_run": len(results),
        "checks": results,
        "not_executable_in_ci": [
            {"name": name, "reason": reason}
            for name, reason in NOT_EXECUTABLE_IN_CI
        ],
    }

    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(json.dumps(status, indent=2, ensure_ascii=False) + "\n",
                          encoding="utf-8")
    print("Wrote %s (%d checks run, %d failed)" % (
        output_path, len(results), sum(1 for r in results if r["status"] != "pass")))

    if any_failed:
        sys.exit(1)
    sys.exit(0)


if __name__ == "__main__":
    raise SystemExit(main())
