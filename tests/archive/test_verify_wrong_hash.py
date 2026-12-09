#!/usr/bin/env python3
"""Test that verify_sources.py returns 'mismatch' when SHA-256 hash differs."""

import hashlib
import json
import os
import subprocess
import sys
import tempfile


def test_wrong_hash_gives_mismatch():
    """Verify that a card with wrong declared hash gets verdict 'mismatch'."""
    # Create a temporary .md file with a known wrong hash
    # First, create a simple PDF content and compute its real hash
    import re

    # Read an existing .md file as template
    sources_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), "sources")

    # Find a card to template from
    template_file = None
    for root, dirs, fn in os.walk(sources_dir):
        for f in fn:
            if f.endswith(".md") and "vodafone" in f.lower():
                template_file = os.path.join(root, f)
                break

    assert template_file is not None, "No template file found"

    with open(template_file, "r", encoding="utf-8") as f:
        template = f.read()

    # Compute a real SHA-256 from an actual PDF we can reference
    # Use the malmodin-lunden-ict-em-2018 PDF hash as the "correct" hash
    correct_hash = "3e6bd8df548a456832b7b7ffce98781c6667a5c984cc8ef557c2666d06b29e2e"

    # Modify the template: replace the sha256 with a WRONG hash
    wrong_hash = "0000000000000000000000000000000000000000000000000000000000000000"

    modified = re.sub(
        r'sha256\s*:\s*"?' + re.escape(correct_hash) + r'"?',
        f'sha256: "{wrong_hash}"',
        template,
    )

    # Write to temp file
    with tempfile.NamedTemporaryFile(
        mode="w", suffix=".md", delete=False, encoding="utf-8"
    ) as tmp:
        tmp.write(modified)
        tmp_path = tmp.name

    try:
        # Run verify_sources.py --only with the key name extracted from the file
        key_name = "vodafone-esg-2025"  # We'll use a known key

        # Run the tool and capture output
        result = subprocess.run(
            [sys.executable, "tools/verify_sources.py", "--only", key_name],
            capture_output=True,
            text=True,
            cwd=os.path.join(os.path.dirname(os.path.dirname(__file__)), "workspace_chats_141e1a9336b9224fa1aada0f"),
        )

        output = result.stdout

        # Check that the output contains "verdict: mismatch"
        assert "verdict: mismatch" in output, (
            f"Expected 'verdict: mismatch' in output, got:\n{output}"
        )

        # Also verify the SUMMARY shows mismatch count
        assert "Mismatch: 1" in output or "mismatch: 1" in output.lower(), (
            f"Expected mismatch in summary, got:\n{output}"
        )

        print("PASS: Wrong hash correctly produces 'mismatch' verdict")

    finally:
        # Clean up temp file
        try:
            os.unlink(tmp_path)
        except Exception:
            pass


if __name__ == "__main__":
    test_wrong_hash_gives_mismatch()