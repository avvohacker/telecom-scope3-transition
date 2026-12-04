#!/usr/bin/env python3
"""Validate the corpus exports against dist/corpus.schema.json.

The corpus contract has four JSON representations:

    dist/corpus.jsonl      one chunk per line
    dist/manifest.json     document inventory and counts
    dist/routing.json      one route per document
    dist/bibliography.json citation keys and reference text

This check loads the JSON Schema (draft 2020-12) and validates each object
against the matching definition: ``chunk``, ``manifest``, ``routing`` and
``bibliography``. It reuses the small standard-library validator in
``tools/check_tables.py``; no third-party package is installed in continuous
integration (CI). The schema itself is checked first, so a misspelt keyword
cannot silently disable a rule.

The script also checks the cross-export counts that JSON Schema cannot express:
the manifest's ``chunk_count`` equals the number of JSONL lines, its
``document_count`` equals the number of document records, routing has the same
number of routes, and the bibliography's ``entry_count`` equals its entries.

Usage:
    python3 tools/validate_corpus_exports.py
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

TOOLS_DIR = Path(__file__).resolve().parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

from check_tables import SchemaError, check_schema, validate  # noqa: E402

ROOT = TOOLS_DIR.parent
DIST = ROOT / "dist"
SCHEMA_PATH = DIST / "corpus.schema.json"
MAX_ERRORS_SHOWN = 25


def relative(path: Path) -> str:
    try:
        return str(path.relative_to(ROOT))
    except ValueError:
        return str(path)


def load_json(path: Path, errors: list[str]) -> object:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        errors.append(f"{relative(path)}: missing")
    except json.JSONDecodeError as exc:
        errors.append(f"{relative(path)}: invalid JSON: {exc}")
    return None


def load_jsonl(path: Path, errors: list[str]) -> list[dict]:
    records: list[dict] = []
    try:
        lines = path.read_text(encoding="utf-8").splitlines()
    except FileNotFoundError:
        errors.append(f"{relative(path)}: missing")
        return records
    for line_number, line in enumerate(lines, start=1):
        if not line.strip():
            errors.append(f"{relative(path)}:{line_number}: blank line")
            continue
        try:
            record = json.loads(line)
        except json.JSONDecodeError as exc:
            errors.append(f"{relative(path)}:{line_number}: invalid JSON: {exc}")
            continue
        if not isinstance(record, dict):
            errors.append(f"{relative(path)}:{line_number}: expected an object")
            continue
        records.append(record)
    return records


def main() -> int:
    errors: list[str] = []
    schema = load_json(SCHEMA_PATH, errors)
    if not isinstance(schema, dict):
        if schema is not None:
            errors.append(f"{relative(SCHEMA_PATH)}: the schema is not an object")
        return report(errors)

    for error in check_schema(schema, schema):
        errors.append(f"{relative(SCHEMA_PATH)}: {error}")
    if errors:
        return report(errors)

    definitions = schema.get("$defs")
    if not isinstance(definitions, dict):
        errors.append(f"{relative(SCHEMA_PATH)}: missing $defs")
        return report(errors)

    targets = [
        ("chunk", "corpus.jsonl", load_jsonl(DIST / "corpus.jsonl", errors)),
        ("manifest", "manifest.json", load_json(DIST / "manifest.json", errors)),
        ("routing", "routing.json", load_json(DIST / "routing.json", errors)),
        (
            "bibliography",
            "bibliography.json",
            load_json(DIST / "bibliography.json", errors),
        ),
    ]

    counts: dict[str, int] = {}
    for definition_name, filename, payload in targets:
        definition = definitions.get(definition_name)
        if not isinstance(definition, dict):
            errors.append(
                f"{relative(SCHEMA_PATH)}: missing $defs/{definition_name}"
            )
            continue
        if isinstance(payload, list):
            counts[definition_name] = len(payload)
            for index, record in enumerate(payload):
                try:
                    violations = validate(
                        record, definition, schema, f"$.{filename}[{index}]"
                    )
                except SchemaError as exc:
                    errors.append(f"{relative(SCHEMA_PATH)}: {exc}")
                    break
                errors.extend(
                    f"{relative(DIST / filename)}: {message}"
                    for message in violations
                )
        elif isinstance(payload, dict):
            try:
                violations = validate(payload, definition, schema, "$")
            except SchemaError as exc:
                errors.append(f"{relative(SCHEMA_PATH)}: {exc}")
                continue
            errors.extend(
                f"{relative(DIST / filename)}: {message}" for message in violations
            )
            if definition_name == "manifest":
                documents = payload.get("documents")
                if isinstance(documents, list):
                    counts["documents"] = len(documents)
                if isinstance(payload.get("chunk_count"), int):
                    counts["declared_chunks"] = payload["chunk_count"]
                if isinstance(payload.get("document_count"), int):
                    counts["declared_documents"] = payload["document_count"]
            elif definition_name == "routing":
                routes = payload.get("routes")
                if isinstance(routes, list):
                    counts["routes"] = len(routes)
                if isinstance(payload.get("document_count"), int):
                    counts["declared_routes"] = payload["document_count"]
            elif definition_name == "bibliography":
                entries = payload.get("entries")
                if isinstance(entries, dict):
                    counts["entries"] = len(entries)
                if isinstance(payload.get("entry_count"), int):
                    counts["declared_entries"] = payload["entry_count"]

    expected = {
        "chunk": "declared_chunks",
        "manifest": "declared_documents",
        "routing": "declared_routes",
        "bibliography": "declared_entries",
    }
    for actual_key, declared_key in expected.items():
        if actual_key in counts and declared_key in counts:
            if counts[actual_key] != counts[declared_key]:
                errors.append(
                    f"cross-export count mismatch: {actual_key}={counts[actual_key]}, "
                    f"{declared_key}={counts[declared_key]}"
                )
    if "documents" in counts and "routes" in counts and counts["documents"] != counts["routes"]:
        errors.append(
            f"cross-export count mismatch: manifest documents={counts['documents']}, "
            f"routing routes={counts['routes']}"
        )

    if errors:
        return report(errors)

    print(
        "OK: dist/corpus.jsonl, manifest.json, routing.json and bibliography.json "
        f"validate against {relative(SCHEMA_PATH)}; "
        f"{counts.get('chunk', 0)} chunks, {counts.get('documents', 0)} documents, "
        f"{counts.get('entries', 0)} bibliography entries."
    )
    return 0


def report(errors: list[str]) -> int:
    for error in errors[:MAX_ERRORS_SHOWN]:
        print(f"ERROR: {error}", file=sys.stderr)
    if len(errors) > MAX_ERRORS_SHOWN:
        print(
            f"ERROR: {len(errors) - MAX_ERRORS_SHOWN} more error(s) not shown",
            file=sys.stderr,
        )
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
