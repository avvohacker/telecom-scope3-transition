#!/usr/bin/env python3
"""Exercise the workflow's cleanup step against a fake GitHub API.

The script is read from .github/workflows/pages.yml itself, so the test fails if
the workflow's shell changes. Only the API host is rewritten to the local mock.
"""

import http.server
import json
import os
import subprocess
import threading

WORKFLOW = ".github/workflows/pages.yml"
PORT = 8123


def extract() -> str:
    lines = open(WORKFLOW, encoding="utf-8").read().splitlines()
    start = next(
        i for i, line in enumerate(lines) if "name: Delete a leftover github-pages artifact" in line
    )
    i = start
    while not lines[i].strip().startswith("run: |"):
        i += 1
    i += 1
    block, indent = [], None
    for line in lines[i:]:
        if not line.strip():
            block.append("")
            continue
        current = len(line) - len(line.lstrip())
        if indent is None:
            indent = current
        if current < indent:
            break
        block.append(line[indent:])
    return "\n".join(block).strip() + "\n"


STATE = {"artifacts": [], "fail_delete": False, "deletes": []}


class Handler(http.server.BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def do_GET(self):
        body = json.dumps(
            {"total_count": len(STATE["artifacts"]), "artifacts": STATE["artifacts"]}
        ).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_DELETE(self):
        if STATE["fail_delete"]:
            self.send_response(500)
            self.send_header("Content-Length", "2")
            self.end_headers()
            self.wfile.write(b"{}")
            return
        artifact_id = int(self.path.rsplit("/", 1)[-1])
        STATE["artifacts"] = [a for a in STATE["artifacts"] if a["id"] != artifact_id]
        STATE["deletes"].append(artifact_id)
        self.send_response(204)
        self.end_headers()


def run(script: str):
    env = dict(os.environ, GH_TOKEN="dummy", REPOSITORY="owner/repo", RUN_ID="1")
    done = subprocess.run(["bash", "-c", script], capture_output=True, text=True, env=env)
    return done.returncode, done.stdout.strip(), done.stderr.strip()


def main() -> int:
    script = extract().replace("https://api.github.com", f"http://127.0.0.1:{PORT}")
    print(f"script estratti {len(script.splitlines())} righe dal workflow")

    server = http.server.ThreadingHTTPServer(("127.0.0.1", PORT), Handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    failures = []

    STATE["artifacts"] = []
    rc, out, err = run(script)
    print(f"\n[1] nessun artifact      -> exit={rc} out={out!r}")
    if rc != 0 or "No github-pages artifact" not in out:
        failures.append("case 1")

    STATE["artifacts"] = [
        {"id": 11, "name": "github-pages"},
        {"id": 12, "name": "github-pages"},
        {"id": 13, "name": "coverage"},
    ]
    STATE["deletes"] = []
    rc, out, err = run(script)
    names = [a["name"] for a in STATE["artifacts"]]
    print(f"[2] due github-pages    -> exit={rc} deletes={STATE['deletes']} rimasti={names}")
    print(f"    out={out.replace(chr(10), ' | ')!r}")
    if rc != 0 or STATE["deletes"] != [11, 12] or names != ["coverage"]:
        failures.append("case 2")

    STATE["artifacts"] = [{"id": 21, "name": "github-pages"}]
    STATE["fail_delete"] = True
    rc, out, err = run(script)
    print(f"[3] DELETE che fallisce -> exit={rc} (deve essere non-zero)")
    print(f"    err={err.splitlines()[-1] if err else ''!r}")
    if rc == 0:
        failures.append("case 3")

    server.shutdown()
    print("\nesito:", "OK" if not failures else f"FALLITO {failures}")
    return 0 if not failures else 1


if __name__ == "__main__":
    raise SystemExit(main())
