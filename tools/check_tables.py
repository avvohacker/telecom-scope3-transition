#!/usr/bin/env python3
"""Validate dist/tables.json against its JSON Schema and cross-check the CSV.

The export in dist/ has two representations: dist/tables.json, nested by table,
and dist/tables.csv, one row per value. This check keeps them honest.

1. dist/tables.json must validate against dist/tables.schema.json, a JSON
   Schema (draft 2020-12) file committed next to it and named in the document's
   top-level $schema field.
2. dist/tables.csv must carry the same rows, in the same order, with the same
   values, and its SHA-256 (Secure Hash Algorithm, 256-bit) checksum must match
   the one recorded in the JSON.
3. The declared counts must agree with the rows actually present: table_count,
   row_count, the CSV row count and the per-table counts in the scope block.

The validator below implements the subset of JSON Schema this repository uses
(type, const, enum, pattern, minimum, maximum, minLength, minItems, minProperties,
required, properties, additionalProperties, items and local $ref), so the check
needs no third-party package and continuous integration (CI) installs nothing. Every schema node is also checked against the keyword list the
validator understands: an unknown keyword fails the run, so a misspelt rule such
as "requried" cannot sit in the schema doing nothing. It prints one line per
error and exits 1 on failure; exit 0 prints a one-line OK.
"""

from __future__ import annotations

import csv
import datetime as dt
import hashlib
import io
import json
import re
import sys
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / "dist"
SCHEMA_PATH = DIST / "tables.schema.json"
JSON_PATH = DIST / "tables.json"
CSV_PATH = DIST / "tables.csv"
MAX_ERRORS_SHOWN = 25

# Keywords the validator enforces. Anything a schema declares outside this set
# and the annotation set below is an error: the validator would ignore it, and a
# typo would therefore disable a rule without any sign.
ENFORCED_KEYWORDS = {
    "$ref",
    "$defs",
    "type",
    "const",
    "enum",
    "pattern",
    "format",
    "minLength",
    "minimum",
    "maximum",
    "minItems",
    "maxItems",
    "items",
    "minProperties",
    "required",
    "properties",
    "additionalProperties",
}

# Annotations and identifiers that carry no assertion and may be ignored safely.
ANNOTATION_KEYWORDS = {
    "$schema",
    "$id",
    "$comment",
    "title",
    "description",
    "version",
    "default",
    "examples",
    "deprecated",
    "readOnly",
    "writeOnly",
}

KNOWN_KEYWORDS = ENFORCED_KEYWORDS | ANNOTATION_KEYWORDS
SCHEMA_MAP_KEYWORDS = ("$defs", "properties")
SCHEMA_SINGLE_KEYWORDS = ("items", "additionalProperties")
TYPE_NAMES = {"object", "array", "string", "integer", "number", "boolean", "null"}
FORMAT_NAMES = {"date", "uri"}
DIALECT = "https://json-schema.org/draft/2020-12/schema"


class SchemaError(Exception):
    """Raised when the schema itself uses an unsupported construct."""


def relative(path: Path) -> str:
    try:
        return str(path.relative_to(ROOT))
    except ValueError:
        return str(path)


def type_matches(value: object, name: str) -> bool:
    if name == "object":
        return isinstance(value, dict)
    if name == "array":
        return isinstance(value, list)
    if name == "string":
        return isinstance(value, str)
    if name == "integer":
        # JSON Schema counts a number with a zero fractional part as an integer,
        # so 1.0 is valid here; the exporter writes plain integers.
        if isinstance(value, bool):
            return False
        if isinstance(value, int):
            return True
        return isinstance(value, float) and value.is_integer()
    if name == "number":
        return isinstance(value, (int, float)) and not isinstance(value, bool)
    if name == "boolean":
        return isinstance(value, bool)
    if name == "null":
        return value is None
    raise SchemaError(f"unknown type {name!r}")


def describe(value: object) -> str:
    if value is None:
        return "null"
    if isinstance(value, bool):
        return "boolean"
    if isinstance(value, int):
        return "integer"
    if isinstance(value, float):
        return "number"
    if isinstance(value, str):
        return "string"
    if isinstance(value, list):
        return "array"
    if isinstance(value, dict):
        return "object"
    return type(value).__name__


def resolve(pointer: str, root: dict) -> dict:
    """Resolve a local JSON pointer such as #/$defs/row against the schema root."""
    if pointer == "#":
        return root
    if not pointer.startswith("#/"):
        raise SchemaError(
            f"unsupported $ref {pointer!r}: only local references are allowed"
        )
    node: object = root
    for part in pointer[2:].split("/"):
        part = part.replace("~1", "/").replace("~0", "~")
        if not isinstance(node, dict) or part not in node:
            raise SchemaError(f"unresolvable $ref {pointer!r}")
        node = node[part]
    if not isinstance(node, dict):
        raise SchemaError(f"$ref {pointer!r} does not point to a schema object")
    return node


def is_number(value: object) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool)


def same_json_value(left: object, right: object) -> bool:
    """Compare JSON values without Python's True == 1 shortcut."""
    if isinstance(left, bool) or isinstance(right, bool):
        return isinstance(left, bool) and isinstance(right, bool) and left is right
    return left == right


def check_schema(schema: object, root: dict, pointer: str = "#") -> list[str]:
    """Check that a schema node and everything below it can be enforced.

    Every key must be a keyword the validator implements or an annotation it may
    ignore, so a misspelt keyword fails instead of disabling a rule silently. The
    shape of each keyword is verified too, and every $ref must resolve.
    """
    if not isinstance(schema, dict):
        return [f"{pointer}: a schema must be an object, found {describe(schema)}"]

    errors: list[str] = []
    for key in schema:
        if key not in KNOWN_KEYWORDS:
            errors.append(
                f"{pointer}: unknown keyword {key!r}; the validator would ignore "
                "it, so a misspelt rule would pass unnoticed"
            )

    if "$schema" in schema and schema["$schema"] != DIALECT:
        errors.append(
            f"{pointer}/$schema: expected {DIALECT!r}, found {schema['$schema']!r}"
        )

    if "$ref" in schema:
        reference = schema["$ref"]
        if not isinstance(reference, str):
            errors.append(f"{pointer}/$ref: must be a string")
        else:
            try:
                resolve(reference, root)
            except SchemaError as exc:
                errors.append(f"{pointer}/$ref: {exc}")
        siblings = sorted((ENFORCED_KEYWORDS - {"$ref"}) & set(schema))
        if siblings:
            errors.append(
                f"{pointer}: $ref next to {', '.join(siblings)}; this validator "
                "applies the reference only, so the sibling rule would be ignored"
            )

    if "type" in schema:
        names = schema["type"]
        names = names if isinstance(names, list) else [names]
        if not names:
            errors.append(f"{pointer}/type: must name at least one type")
        for name in names:
            if not isinstance(name, str) or name not in TYPE_NAMES:
                errors.append(f"{pointer}/type: unknown type {name!r}")

    if "enum" in schema:
        values = schema["enum"]
        if not isinstance(values, list) or not values:
            errors.append(f"{pointer}/enum: must be a non-empty list")

    if "required" in schema:
        names = schema["required"]
        if not isinstance(names, list) or not all(
            isinstance(name, str) for name in names
        ):
            errors.append(f"{pointer}/required: must be a list of property names")

    if "pattern" in schema:
        pattern = schema["pattern"]
        if not isinstance(pattern, str):
            errors.append(f"{pointer}/pattern: must be a string")
        else:
            try:
                re.compile(pattern)
            except re.error as exc:
                errors.append(f"{pointer}/pattern: not a valid regular expression: {exc}")

    if "format" in schema:
        fmt = schema["format"]
        if not isinstance(fmt, str) or fmt not in FORMAT_NAMES:
            errors.append(
                f"{pointer}/format: expected one of {', '.join(sorted(FORMAT_NAMES))}, "
                f"found {fmt!r}"
            )

    for key in ("minimum", "maximum", "minLength", "minItems", "maxItems", "minProperties"):
        if key in schema and not is_number(schema[key]):
            errors.append(f"{pointer}/{key}: must be a number, found {describe(schema[key])}")

    for key in SCHEMA_MAP_KEYWORDS:
        if key not in schema:
            continue
        children = schema[key]
        if not isinstance(children, dict):
            errors.append(f"{pointer}/{key}: must be an object of schemas")
            continue
        for name, child in children.items():
            errors.extend(check_schema(child, root, f"{pointer}/{key}/{name}"))

    for key in SCHEMA_SINGLE_KEYWORDS:
        if key not in schema:
            continue
        child = schema[key]
        if isinstance(child, bool):
            continue
        errors.extend(check_schema(child, root, f"{pointer}/{key}"))

    return errors


def validate(instance: object, schema: dict, root: dict, path: str = "$") -> list[str]:
    """Return every schema violation of instance under path."""
    if not isinstance(schema, dict):
        raise SchemaError(f"{path}: schema is not an object")

    if "$ref" in schema:
        return validate(instance, resolve(schema["$ref"], root), root, path)

    errors: list[str] = []

    expected_type = schema.get("type")
    if expected_type is not None:
        names = expected_type if isinstance(expected_type, list) else [expected_type]
        if not any(type_matches(instance, name) for name in names):
            return [
                f"{path}: expected {' or '.join(names)}, found {describe(instance)}"
            ]

    if "const" in schema and not same_json_value(instance, schema["const"]):
        errors.append(f"{path}: expected {schema['const']!r}, found {instance!r}")

    if "enum" in schema and not any(
        same_json_value(instance, value) for value in schema["enum"]
    ):
        errors.append(
            f"{path}: {instance!r} is not one of {', '.join(map(repr, schema['enum']))}"
        )

    if isinstance(instance, str):
        pattern = schema.get("pattern")
        if pattern is not None and re.search(pattern, instance) is None:
            errors.append(f"{path}: {instance!r} does not match {pattern!r}")
        fmt = schema.get("format")
        if fmt == "date":
            try:
                dt.date.fromisoformat(instance)
            except ValueError:
                errors.append(f"{path}: {instance!r} is not an ISO date")
        elif fmt == "uri":
            parsed = urlsplit(instance)
            if not parsed.scheme or any(char.isspace() for char in instance):
                errors.append(f"{path}: {instance!r} is not an absolute URI")
        if "minLength" in schema and len(instance) < schema["minLength"]:
            errors.append(f"{path}: shorter than {schema['minLength']} characters")

    if is_number(instance):
        if "minimum" in schema and instance < schema["minimum"]:
            errors.append(f"{path}: {instance} is below the minimum {schema['minimum']}")
        if "maximum" in schema and instance > schema["maximum"]:
            errors.append(f"{path}: {instance} is above the maximum {schema['maximum']}")

    if isinstance(instance, list):
        if "minItems" in schema and len(instance) < schema["minItems"]:
            errors.append(f"{path}: has {len(instance)} items, fewer than {schema['minItems']}")
        if "maxItems" in schema and len(instance) > schema["maxItems"]:
            errors.append(f"{path}: has {len(instance)} items, more than {schema['maxItems']}")
        items = schema.get("items")
        if items is not None:
            for index, item in enumerate(instance):
                errors.extend(validate(item, items, root, f"{path}[{index}]"))

    if isinstance(instance, dict):
        if "minProperties" in schema and len(instance) < schema["minProperties"]:
            errors.append(
                f"{path}: has {len(instance)} properties, fewer than "
                f"{schema['minProperties']}"
            )
        properties = schema.get("properties", {})
        for name in schema.get("required", []):
            if name not in instance:
                errors.append(f"{path}: missing required property {name!r}")
        for name, subschema in properties.items():
            if name in instance:
                errors.extend(
                    validate(instance[name], subschema, root, f"{path}.{name}")
                )
        additional = schema.get("additionalProperties")
        if additional is not None:
            extra = [name for name in instance if name not in properties]
            if additional is False:
                for name in extra:
                    errors.append(f"{path}: unexpected property {name!r}")
            elif isinstance(additional, dict):
                for name in extra:
                    errors.extend(
                        validate(instance[name], additional, root, f"{path}.{name}")
                    )

    return errors


def truncate(text: str, limit: int = 120) -> str:
    return text if len(text) <= limit else text[: limit - 3] + "..."


def compare_value(
    path: str, expected: object, text: str | None, errors: list[str]
) -> None:
    """Compare one CSV cell with its typed JSON value."""
    if text is None:
        errors.append(f"{path}: the CSV row has no cell for this column")
        return
    if expected is None:
        if text != "":
            errors.append(f"{path}: expected an empty cell, CSV has {truncate(text)!r}")
        return
    if isinstance(expected, bool):
        if text != ("true" if expected else "false"):
            errors.append(f"{path}: expected {expected}, CSV has {truncate(text)!r}")
        return
    if isinstance(expected, int):
        try:
            actual = int(text)
        except ValueError:
            errors.append(f"{path}: expected the integer {expected}, CSV has {truncate(text)!r}")
            return
        if actual != expected:
            errors.append(f"{path}: expected {expected}, CSV has {actual}")
        return
    if isinstance(expected, float):
        try:
            actual = float(text)
        except ValueError:
            errors.append(f"{path}: expected the number {expected}, CSV has {truncate(text)!r}")
            return
        if actual != expected:
            errors.append(f"{path}: expected {expected}, CSV has {actual}")
        return
    if isinstance(expected, str):
        if text != expected:
            errors.append(
                f"{path}: expected {truncate(expected)!r}, CSV has {truncate(text)!r}"
            )
        return
    if isinstance(expected, dict):
        canonical = json.dumps(expected, ensure_ascii=False, separators=(",", ":"))
        if text != canonical:
            errors.append(
                f"{path}: cells_json differs from the JSON row's cells "
                f"(expected {truncate(canonical)!r}, CSV has {truncate(text)!r})"
            )
        return
    errors.append(f"{path}: cannot compare a {describe(expected)} value")


def cross_check(payload: dict, csv_bytes: bytes, errors: list[str]) -> int:
    """Check the JSON's internal counts and its correspondence with the CSV."""
    tables = payload["tables"]
    csv_meta = payload["csv"]
    table_total = len(tables)
    rows = [(table, row) for table in tables for row in table["rows"]]
    row_total = len(rows)

    if payload["table_count"] != table_total:
        errors.append(
            f"$.table_count: declared {payload['table_count']}, found {table_total} tables"
        )
    if payload["row_count"] != row_total:
        errors.append(
            f"$.row_count: declared {payload['row_count']}, found {row_total} rows"
        )
    if csv_meta["row_count"] != row_total:
        errors.append(
            f"$.csv.row_count: declared {csv_meta['row_count']}, found {row_total} rows"
        )

    actual_hash = hashlib.sha256(csv_bytes).hexdigest()
    if csv_meta["sha256"] != actual_hash:
        errors.append(
            f"$.csv.sha256: does not match {relative(CSV_PATH)} "
            "(run python3 tools/export_tables.py)"
        )

    included = payload["scope"]["included"]
    if len(included) != table_total:
        errors.append(
            f"$.scope.included: lists {len(included)} tables, found {table_total}"
        )
    for position, (entry, table) in enumerate(zip(included, tables)):
        entry_path = f"$.scope.included[{position}]"
        for field in ("table_id", "section", "family"):
            if entry[field] != table[field]:
                errors.append(
                    f"{entry_path}.{field}: {entry[field]!r} does not match the "
                    f"table's {table[field]!r}"
                )
        if entry["row_count"] != len(table["rows"]):
            errors.append(
                f"{entry_path}.row_count: declared {entry['row_count']}, found "
                f"{len(table['rows'])} rows"
            )

    for table_index, table in enumerate(tables):
        for row_index, row in enumerate(table["rows"], start=1):
            row_path = f"$.tables[{table_index}].rows[{row_index - 1}]"
            if row["table_id"] != table["table_id"]:
                errors.append(
                    f"{row_path}.table_id: {row['table_id']!r} does not match its "
                    f"table's {table['table_id']!r}"
                )
            if row["row_number"] != row_index:
                errors.append(
                    f"{row_path}.row_number: expected {row_index}, found "
                    f"{row['row_number']}"
                )

    if not rows:
        errors.append("$.tables: contains no rows to compare with the CSV")
        return row_total

    reader = csv.DictReader(
        io.StringIO(csv_bytes.decode("utf-8"), newline=""), dialect="excel"
    )
    csv_rows = list(reader)
    first_row = rows[0][1]
    expected_header = [
        "cells_json" if name == "cells" else name for name in first_row
    ]
    if reader.fieldnames != expected_header:
        missing = [name for name in expected_header if name not in (reader.fieldnames or [])]
        extra = [name for name in (reader.fieldnames or []) if name not in expected_header]
        detail = []
        if missing:
            detail.append(f"missing {', '.join(missing)}")
        if extra:
            detail.append(f"unexpected {', '.join(extra)}")
        errors.append(
            f"{relative(CSV_PATH)}: header does not match the JSON row fields"
            + (f" ({'; '.join(detail)})" if detail else "")
        )

    if len(csv_rows) != len(rows):
        errors.append(
            f"{relative(CSV_PATH)}: has {len(csv_rows)} data rows, JSON has {len(rows)}"
        )

    for index, ((_table, row), csv_row) in enumerate(zip(rows, csv_rows), start=2):
        if None in csv_row:
            errors.append(f"{relative(CSV_PATH)} row {index}: more cells than columns")
            continue
        location = (
            f"{relative(CSV_PATH)} row {index} "
            f"({row['table_id']} row {row['row_number']})"
        )
        for name in expected_header:
            key = "cells" if name == "cells_json" else name
            compare_value(f"{location}, column {name}", row[key], csv_row[name], errors)

    return row_total


def load_json(path: Path, errors: list[str]) -> object:
    try:
        text = path.read_text(encoding="utf-8")
    except FileNotFoundError:
        errors.append(f"{relative(path)}: missing")
        return None
    try:
        return json.loads(text)
    except json.JSONDecodeError as exc:
        errors.append(f"{relative(path)}: invalid JSON: {exc}")
        return None


def main() -> int:
    errors: list[str] = []
    schema = load_json(SCHEMA_PATH, errors)
    payload = load_json(JSON_PATH, errors)
    try:
        csv_bytes = CSV_PATH.read_bytes()
    except FileNotFoundError:
        csv_bytes = None
        errors.append(f"{relative(CSV_PATH)}: missing")

    if not isinstance(schema, dict):
        if schema is not None:
            errors.append(f"{relative(SCHEMA_PATH)}: the schema is not an object")
    else:
        for error in check_schema(schema, schema):
            errors.append(f"{relative(SCHEMA_PATH)}: {error}")
        if isinstance(payload, (dict, list)) and not errors:
            try:
                errors.extend(validate(payload, schema, schema))
            except SchemaError as exc:
                errors.append(f"{relative(SCHEMA_PATH)}: {exc}")

    row_total = 0
    table_total = 0
    if isinstance(payload, dict) and not errors:
        table_total = len(payload["tables"])
        try:
            row_total = cross_check(payload, csv_bytes, errors)
        except (KeyError, TypeError, IndexError) as exc:
            errors.append(
                "cannot cross-check the CSV because the JSON is missing the "
                f"expected structure ({exc!r})"
            )

    if errors:
        for error in errors[:MAX_ERRORS_SHOWN]:
            print(f"ERROR: {error}", file=sys.stderr)
        if len(errors) > MAX_ERRORS_SHOWN:
            print(
                f"ERROR: {len(errors) - MAX_ERRORS_SHOWN} more error(s) not shown",
                file=sys.stderr,
            )
        return 1

    print(
        f"OK: {relative(JSON_PATH)} validates against "
        f"{relative(SCHEMA_PATH)}; {row_total} rows across {table_total} tables "
        f"match {relative(CSV_PATH)}."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
