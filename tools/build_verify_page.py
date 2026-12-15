#!/usr/bin/env python3
"""Publish the verification guide as a page of the site.

The source of truth is docs/verification-guide.md. This tool reads it and writes
docs/how-to-verify.html, so the public page cannot drift from the guide: there
is no second copy of the text. The conversion is structural (headings, code
blocks, tables, lists, links, inline code); it adds no content of its own.

Usage:
    python3 tools/build_verify_page.py            # write docs/how-to-verify.html
    python3 tools/build_verify_page.py --check    # exit 1 if the page is stale
"""

from __future__ import annotations

import argparse
import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GUIDE = ROOT / "docs" / "verification-guide.md"
PAGE = ROOT / "docs" / "how-to-verify.html"
STATUS = ROOT / "docs" / "reports" / "external-checks-status.json"

SITE_URL = "https://avvohacker.github.io/telecom-scope3-transition"


def esc(text):
    return html.escape(text, quote=True)


def inline(text):
    """Convert inline markdown (code, bold, links) to HTML."""
    # code spans
    text = re.sub(r"`([^`]+)`", lambda m: "<code>%s</code>" % esc(m.group(1)), text)
    # bold
    text = re.sub(r"\*\*([^*]+)\*\*", lambda m: "<strong>%s</strong>" % esc(m.group(1)), text)
    # links [label](url)
    def link(m):
        label = m.group(1)
        url = m.group(2)
        return '<a href="%s">%s</a>' % (esc(url), esc(label))
    text = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", link, text)
    return text


def convert(md):
    lines = md.splitlines()
    out = []
    i = 0
    n = len(lines)
    # skip title? keep it
    while i < n:
        line = lines[i]
        # observed-runs status table injected from external-checks-status.json
        if line.strip() == "<!-- EXTERNAL_CHECKS_STATUS_TABLE -->":
            out.append("__EXTERNAL_CHECKS_STATUS_TABLE__")
            i += 1
            continue
        # fenced code block
        if line.strip().startswith("```"):
            code_lines = []
            i += 1
            while i < n and not lines[i].strip().startswith("```"):
                code_lines.append(lines[i])
                i += 1
            i += 1  # skip closing fence
            out.append("<pre><code>%s</code></pre>" % esc("\n".join(code_lines)))
            continue
        # heading
        m = re.match(r"^(#{1,6})\s+(.*)$", line)
        if m:
            level = len(m.group(1))
            out.append("<h%d>%s</h%d>" % (level, inline(m.group(2)), level))
            i += 1
            continue
        # table
        if "|" in line and i + 1 < n and re.match(r"^\s*\|[-| :]+\|\s*$", lines[i + 1]):
            # header
            header = [c.strip() for c in line.strip().strip("|").split("|")]
            i += 2  # skip header + separator
            rows = []
            while i < n and "|" in lines[i] and lines[i].strip().startswith("|"):
                rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")])
                i += 1
            out.append("<table>")
            out.append("<thead><tr>" + "".join("<th>%s</th>" % inline(c) for c in header) + "</tr></thead>")
            out.append("<tbody>")
            for r in rows:
                out.append("<tr>" + "".join("<td>%s</td>" % inline(c) for c in r) + "</tr>")
            out.append("</tbody></table>")
            continue
        # bullet list
        if re.match(r"^\s*[-*]\s+", line):
            items = []
            while i < n and re.match(r"^\s*[-*]\s+", lines[i]):
                items.append(re.sub(r"^\s*[-*]\s+", "", lines[i]))
                i += 1
            out.append("<ul>" + "".join("<li>%s</li>" % inline(it) for it in items) + "</ul>")
            continue
        # numbered list
        if re.match(r"^\s*\d+\.\s+", line):
            items = []
            while i < n and re.match(r"^\s*\d+\.\s+", lines[i]):
                items.append(re.sub(r"^\s*\d+\.\s+", "", lines[i]))
                i += 1
            out.append("<ol>" + "".join("<li>%s</li>" % inline(it) for it in items) + "</ol>")
            continue
        # blank line
        if line.strip() == "":
            i += 1
            continue
        # paragraph: collect consecutive non-special lines
        para = []
        while (i < n and lines[i].strip() != "" and not lines[i].strip().startswith("```")
               and not re.match(r"^(#{1,6})\s+", lines[i])
               and not (re.match(r"^\s*[-*]\s+", lines[i]))
               and not (re.match(r"^\s*\d+\.\s+", lines[i]))
               and "|" not in lines[i]):
            para.append(lines[i])
            i += 1
        if para:
            out.append("<p>%s</p>" % inline(" ".join(para)))
            continue
        i += 1
    return "\n".join(out)


def render_status_table(status):
    """Render the observed external-check runs as HTML from the status file."""
    if not status:
        return ("<p>No external check run has been recorded yet. "
                "Run <code>bash check_all_external.sh</code> to create one.</p>")
    date = status.get("date", "")
    run_id = status.get("run_id", "")
    checks = status.get("checks", [])
    not_exec = status.get("not_executable_in_ci", [])
    parts = []
    parts.append("<p>Run on %s (run id %s). Checks actually run: %d.</p>"
                 % (date, run_id, status.get("checks_run", len(checks))))
    parts.append("<table>")
    parts.append("<thead><tr><th>Control (command)</th><th>Status</th>"
                 "<th>Duration (s)</th><th>Detail</th></tr></thead>")
    parts.append("<tbody>")
    for check in checks:
        parts.append("<tr><td><code>%s</code></td><td>%s</td><td>%s</td>"
                     "<td>%s</td></tr>"
                     % (check.get("command", check.get("name", "")),
                        check.get("status", ""),
                        check.get("duration_seconds", ""),
                        check.get("detail", "")))
    parts.append("</tbody></table>")
    if not_exec:
        parts.append("<h4>Not executable in CI</h4>")
        parts.append("<ul>")
        for item in not_exec:
            parts.append("<li><code>%s</code> — %s</li>"
                         % (item.get("name", ""), item.get("reason", "")))
        parts.append("</ul>")
    # machine-readable date marker for the guardian check
    parts.append("<!-- external-checks-date: %s -->" % date)
    parts.append("<!-- external-checks-run-id: %s -->" % run_id)
    return "\n".join(parts)


def build_html(body):
    return """<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>How to verify this corpus · Scope 3 in Telecommunications</title>
  <meta name="description" content="How an external reader can verify the corpus on their own: steps, commands, what is reproducible and what is not.">
  <link rel=\"canonical\" href=\"%s/how-to-verify.html\">
  <link rel=\"stylesheet\" href=\"assets/style.css?v=20261209a\">
</head>
<body>
  <header class=\"site-header\">
    <a class=\"site-title\" href=\"index.html\">Scope 3 in Telecommunications</a>
    <nav>
      <a href=\"findings.html\">Findings</a>
      <a href=\"verification.html\">Verification</a>
      <a href=\"estimates.html\">Estimates</a>
      <a href=\"method.html\">Method</a>
      <a href=\"corpus.html\">Corpus</a>
      <a href=\"sources.html\">Sources</a>
      <a href=\"data.html\">Data</a>
      <a href=\"gaps.html\">Gaps</a>
      <a href=\"search.html\">Search</a>
      <a href=\"about.html\">About</a>
    </nav>
  </header>

  <main>
    <p class=\"kicker\">Verification</p>
    <h1>How to verify this corpus on your own</h1>
    <p class=\"lede\">Generated from <code>docs/verification-guide.md</code> by <code>tools/build_verify_page.py</code>. The guide is the source of truth; this page is its published form.</p>

    <section>
%s
    </section>

    <p class=\"small\">Source: <a href=\"https://github.com/avvohacker/telecom-scope3-transition/blob/main/docs/verification-guide.md\">docs/verification-guide.md</a>.</p>
  </main>
</body>
</html>
""" % (SITE_URL, body)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args(argv)

    md = GUIDE.read_text(encoding="utf-8")
    # drop the top-level title line (we render our own h1)
    body_md = md
    body = convert(body_md)
    status = None
    if STATUS.is_file():
        try:
            status = json.loads(STATUS.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            status = None
    table_html = render_status_table(status)
    body = body.replace("__EXTERNAL_CHECKS_STATUS_TABLE__", table_html)
    content = build_html(body)

    if args.check:
        if not PAGE.is_file():
            print("page missing: %s" % PAGE, file=sys.stderr)
            return 1
        if PAGE.read_text(encoding="utf-8") != content:
            print("how-to-verify.html is out of date", file=sys.stderr)
            return 1
        print("OK: how-to-verify.html is up to date")
        return 0

    PAGE.write_text(content, encoding="utf-8")
    print("Wrote %s" % PAGE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
