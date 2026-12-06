#!/usr/bin/env python3
"""Contract tests for the versioned snapshot's ``checksums.sha256``.

The workflow verifies the snapshot with ``sha256sum -c
docs/dist/<version>/checksums.sha256``, run from the repository root. That only
works when every line names the file by its path from the root, so this test
pins the two properties the command relies on:

- every entry points at ``docs/dist/<version>/<name>``, with a plain file name
  and no directory part of its own, and no name appears twice;
- the entries cover exactly the files in the snapshot, apart from the checksum
  file itself, and each digest is the SHA-256 of the file's bytes.

A regenerated checksum file that lists bare names, as one did on 2026-12-05,
fails here instead of failing the deployment after the push.

The tests read only committed files: no network, no clock and no third-party
package.
"""

from __future__ import annotations

import hashlib
import json
import re
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "dist" / "manifest.json"
CHECKSUM_NAME = "checksums.sha256"

# One line of a sha256sum file: the digest, two spaces, the file name.
ENTRY_RE = re.compile(r"^([0-9a-f]{64})  (\S+)$")


def snapshot_dir() -> tuple[Path, str]:
    """Return the current snapshot directory and its ``v<version>`` name."""
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    version = "v" + str(manifest["corpus_version"])
    return ROOT / "docs" / "dist" / version, version


def read_entries(path: Path) -> list[tuple[str, str]]:
    """Return the (digest, path) pairs of a checksum file, rejecting bad lines."""
    entries = []
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            continue
        match = ENTRY_RE.match(line)
        if match is None:
            raise AssertionError(f"{path.name}:{number}: not a sha256sum line: {line!r}")
        entries.append((match.group(1), match.group(2)))
    return entries


def verify(snapshot: Path, version: str) -> list[str]:
    """Return the problems with one snapshot's checksum file, read from its root."""
    checksum_file = snapshot / CHECKSUM_NAME
    if not checksum_file.is_file():
        return [f"missing {checksum_file.name} in the snapshot"]
    prefix = f"docs/dist/{version}/"
    try:
        entries = read_entries(checksum_file)
    except AssertionError as exc:
        return [str(exc)]
    if not entries:
        return [f"{checksum_file.name}: no entries"]

    errors: list[str] = []
    seen: dict[str, str] = {}
    for digest, path in entries:
        if not path.startswith(prefix):
            errors.append(f"{path}: not under {prefix} (sha256sum -c runs from the root)")
            continue
        name = path[len(prefix) :]
        if not name or "/" in name:
            errors.append(f"{path}: not a file directly under {prefix}")
            continue
        if name in seen:
            errors.append(f"{path}: listed twice")
        seen[name] = digest

    present = {path.name for path in snapshot.iterdir() if path.is_file()}
    expected = present - {CHECKSUM_NAME}
    missing = sorted(expected - set(seen))
    extra = sorted(set(seen) - expected)
    if missing:
        errors.append(f"not checksummed: {', '.join(missing)}")
    if extra:
        errors.append(f"no such file in the snapshot: {', '.join(extra)}")

    for name, digest in sorted(seen.items()):
        target = snapshot / name
        if not target.is_file():
            continue
        actual = hashlib.sha256(target.read_bytes()).hexdigest()
        if actual != digest:
            errors.append(f"{prefix}{name}: digest does not match the file")
    return errors


class ChecksumSnapshotTests(unittest.TestCase):
    """The committed snapshot must verify from the repository root."""

    def test_committed_snapshot_verifies(self) -> None:
        snapshot, version = snapshot_dir()
        self.assertEqual(verify(snapshot, version), [])

    def test_snapshot_covers_the_exported_files(self) -> None:
        snapshot, version = snapshot_dir()
        names = {path.name for path in snapshot.iterdir() if path.is_file()}
        names.discard(CHECKSUM_NAME)
        self.assertEqual(names, {path.name for path in (ROOT / "dist").iterdir()})


class ChecksumFormatTests(unittest.TestCase):
    """The check itself must reject what ``sha256sum -c`` cannot resolve."""

    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.snapshot = Path(self._tmp.name) / "docs" / "dist" / "v9.9"
        self.snapshot.mkdir(parents=True)
        (self.snapshot / "corpus.jsonl").write_text("{}\n", encoding="utf-8")

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def digest(self, name: str) -> str:
        return hashlib.sha256((self.snapshot / name).read_bytes()).hexdigest()

    def test_bare_names_are_rejected(self) -> None:
        # The regression that broke the deployment: a file written from inside
        # the snapshot directory lists file names only.
        (self.snapshot / CHECKSUM_NAME).write_text(
            f"{self.digest('corpus.jsonl')}  corpus.jsonl\n", encoding="utf-8"
        )
        errors = verify(self.snapshot, "v9.9")
        self.assertTrue(any("not under docs/dist/v9.9/" in error for error in errors))

    def test_prefixed_names_pass(self) -> None:
        (self.snapshot / CHECKSUM_NAME).write_text(
            f"{self.digest('corpus.jsonl')}  docs/dist/v9.9/corpus.jsonl\n",
            encoding="utf-8",
        )
        self.assertEqual(verify(self.snapshot, "v9.9"), [])

    def test_wrong_digest_is_rejected(self) -> None:
        (self.snapshot / CHECKSUM_NAME).write_text(
            f"{'0' * 64}  docs/dist/v9.9/corpus.jsonl\n", encoding="utf-8"
        )
        errors = verify(self.snapshot, "v9.9")
        self.assertTrue(any("does not match" in error for error in errors))

    def test_missing_file_is_rejected(self) -> None:
        (self.snapshot / "routing.json").write_text("{}\n", encoding="utf-8")
        (self.snapshot / CHECKSUM_NAME).write_text(
            f"{self.digest('corpus.jsonl')}  docs/dist/v9.9/corpus.jsonl\n",
            encoding="utf-8",
        )
        errors = verify(self.snapshot, "v9.9")
        self.assertTrue(any("not checksummed" in error for error in errors))

    def test_empty_file_is_rejected(self) -> None:
        (self.snapshot / CHECKSUM_NAME).write_text("", encoding="utf-8")
        errors = verify(self.snapshot, "v9.9")
        self.assertTrue(any("no entries" in error for error in errors))


if __name__ == "__main__":
    unittest.main()
