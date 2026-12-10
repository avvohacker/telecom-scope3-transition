# --- verify_sources.py: emit a run report (--output-report) with verdict, http reason, date, unchecked count
p="tools/verify_sources.py"; s=open(p,encoding="utf-8").read()

# 1) docstring: add the report paragraph before closing quotes of module docstring (after --timeout paragraph)
old_doc = '''must be declared in the run log.
"""'''
new_doc = '''must be declared in the run log.

`--output-report PATH` writes a JSON run report: one row per card in the
block with key, address, verdict, the HTTP reason when the answer is not
`ok`, and seconds; plus the run date, the per-request timeout used, the
verdict counts, and `unchecked`: how many of the register's cards were
outside this block and therefore not checked by this run. The report is
the honest summary a schedule or a page can publish; the console is only
for a person watching.
"""'''
assert old_doc in s; s=s.replace(old_doc,new_doc,1)

# 2) helper functions before chunk_keys
helper = '''
def http_reason_for(url, headers=None, timeout=REQUEST_TIMEOUT):
    """Base name of the HTTP answer, e.g. `http-403`, `http-200`, or `no-answer`.

    One short request, used only to name a non-`ok` verdict in the run
    report. The verdict itself is never changed by this probe.
    """
    probe_headers = dict(headers or DOWNLOAD_HEADERS)
    try:
        req = urllib.request.Request(url, headers=probe_headers)
        with browser_opener().open(req, timeout=timeout) as resp:
            return f"http-{resp.status}"
    except urllib.error.HTTPError as exc:
        return f"http-{exc.code}"
    except Exception:
        return "no-answer"


def run_report_rows(results, timeout=REQUEST_TIMEOUT):
    """One report row per checked card, with the HTTP reason for a non-ok verdict."""
    rows = []
    for result in results:
        verdict = result["verdict"]
        reason = None
        if verdict == "unreachable" and result.get("url"):
            reason = http_reason_for(result["url"], timeout=timeout)
        elif verdict == "mismatch":
            reason = "bytes-differ"
        elif verdict == "wrong-endpoint":
            reason = "no-pdf-link"
        rows.append({
            "key": result["key"],
            "url": result.get("url"),
            "verdict": verdict,
            "reason": reason,
        })
    return rows


def chunk_keys'''
s=s.replace("\ndef chunk_keys", helper, 1)

# 3) argparse: --output-report
old_arg = '''    parser.add_argument("--output-state", default=None,'''
new_arg = '''    parser.add_argument("--output-report", default=None,
                        help="write a JSON run report (one row per card, with reason and unchecked count)")
    parser.add_argument("--output-state", default=None,'''
assert old_arg in s; s=s.replace(old_arg,new_arg,1)

# 4) after block summary print and before state write: write report.
# Anchor on the state comment start.
old_state = '''    # Write state file if requested. With --chunk-* the file holds this block'''
new_state = '''    if args.output_report:
        rows = run_report_rows(results, timeout=args.timeout)
        counts = {}
        for row in rows:
            counts[row["verdict"]] = counts.get(row["verdict"], 0) + 1
        report = {
            "date": time.strftime("%Y-%m-%d"),
            "timeout_seconds": args.timeout,
            "chunk": {"size": args.chunk_size, "index": args.chunk_index,
                      "of_register": len(all_keys)},
            "checked": len(rows),
            "unchecked": len(all_keys) - len(keys_to_check),
            "counts": counts,
            "rows": rows,
        }
        with open(args.output_report, "w", encoding="utf-8") as fh:
            json.dump(report, fh, indent=1, ensure_ascii=False)
            fh.write("\\n")
        print(f"Run report: {args.output_report} ({len(rows)} checked, "
              f"{report['unchecked']} unchecked)")

    # Write state file if requested. With --chunk-* the file holds this block'''
assert old_state in s; s=s.replace(old_state,new_state,1)
open(p,"w",encoding="utf-8").write(s)
print("patched verify_sources report")
