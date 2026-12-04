#!/usr/bin/env python3
"""Regression tests for corpus validation and chunk metadata."""

from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TOOLS = ROOT / "tools"
if str(TOOLS) not in sys.path:
    sys.path.insert(0, str(TOOLS))

import build_corpus  # noqa: E402


def metadata(**overrides) -> dict:
    values = {
        "id": "S3-TEL-XX",
        "title": "Fixture",
        "level": "foundational",
        "scope3_categories": [1],
        "telecom_segments": ["mobile network operator"],
        "methods": ["average-data"],
        "key_sources": ["GHGP-S3"],
        "last_reviewed": "2026-12-04",
        "status": "v0.6",
        "part": "foundations",
        "order": 1,
        "summary": "Fixture summary.",
        "questions": ["What does the fixture test?"],
    }
    values.update(overrides)
    return values


class CitationValidationTest(unittest.TestCase):
    def validate_body(self, body: str):
        path = ROOT / "corpus" / "fixture.md"
        return build_corpus.validate([(path, metadata(), body)], {"GHGP-S3"})

    def test_empty_locator_after_comma_is_rejected(self) -> None:
        for body in (
            "## Section\n\n[GHGP-S3, ]\n",
            "## Section\n\n[GHGP-S3,   ]\n",
        ):
            with self.subTest(body=body):
                errors, _warnings = self.validate_body(body)
                self.assertIn(
                    "citation 'GHGP-S3' has no page, section, table or criterion locator",
                    "\n".join(errors),
                )

    def test_locator_is_still_accepted(self) -> None:
        errors, _warnings = self.validate_body("## Section\n\n[GHGP-S3, §5.4]\n")
        self.assertEqual(errors, [])


class ManifestTest(unittest.TestCase):
    def test_auxiliary_order_is_an_integer(self) -> None:
        manifest = json.loads(
            (ROOT / "dist" / "manifest.json").read_text(encoding="utf-8")
        )
        auxiliary = manifest["auxiliary"]
        self.assertEqual(len(auxiliary), 1)
        self.assertIsInstance(auxiliary[0]["order"], int)
        self.assertEqual(auxiliary[0]["order"], 2)


class SummaryChunkTest(unittest.TestCase):
    def test_synthetic_summary_has_no_source_heading(self) -> None:
        body = "# Fixture\n\n## Section\n\nBody text.\n"
        chunks = build_corpus.chunk_document("S3-TEL-XX", metadata(), body)
        summary = next(
            chunk for chunk in chunks if chunk["heading_path"][-1] == "Summary"
        )
        section = next(
            chunk for chunk in chunks if chunk["heading_path"][-1] == "Section"
        )

        self.assertFalse(summary["has_source_heading"])
        self.assertTrue(section["has_source_heading"])

    def test_real_summary_heading_is_marked_as_source(self) -> None:
        body = (
            "# Fixture\n\n"
            "## Summary\n\n"
            "Actual summary.\n\n"
            "## Section\n\n"
            "Body text.\n"
        )
        chunks = build_corpus.chunk_document("S3-TEL-XX", metadata(), body)
        summaries = [
            chunk for chunk in chunks if chunk["heading_path"][-1] == "Summary"
        ]

        self.assertEqual(
            [chunk["has_source_heading"] for chunk in summaries], [False, True]
        )


if __name__ == "__main__":
    unittest.main()
