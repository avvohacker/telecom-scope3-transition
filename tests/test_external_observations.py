#!/usr/bin/env python3
"""Guard the downloads recorded outside the automated fetcher.

Some publishers serve a file only to a real browser session. The repository
records that download in docs/sources/external-observations.json, and a card is
`ok-external` only when it declares the same SHA-256 and byte count as the
recorded file.
"""

import json
import os
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))

import build_verification
import verify_sources

OBSERVATIONS = os.path.join(ROOT, "docs", "sources", "external-observations.json")
STATE = os.path.join(ROOT, "docs", "sources", "verification-state.json")

SHA_A = "a" * 64
SHA_B = "b" * 64


def load_observations():
    with open(OBSERVATIONS, "r", encoding="utf-8") as handle:
        return json.load(handle)["observations"]


class ObservationVerdictTest(unittest.TestCase):
    def test_matching_hash_bytes_and_pages_is_ok_external(self):
        observation = {"sha256": SHA_A, "bytes": 10, "pages": 3}
        self.assertEqual(verify_sources.verdict_for_observation(SHA_A, 10, 3, observation), "ok-external")

    def test_missing_declared_pages_still_matches(self):
        observation = {"sha256": SHA_A, "bytes": 10, "pages": 3}
        self.assertEqual(verify_sources.verdict_for_observation(SHA_A, 10, None, observation), "ok-external")

    def test_wrong_hash_is_mismatch(self):
        observation = {"sha256": SHA_A, "bytes": 10, "pages": 3}
        self.assertEqual(verify_sources.verdict_for_observation(SHA_B, 10, 3, observation), "mismatch")

    def test_wrong_byte_count_is_mismatch(self):
        observation = {"sha256": SHA_A, "bytes": 10, "pages": 3}
        self.assertEqual(verify_sources.verdict_for_observation(SHA_A, 11, 3, observation), "mismatch")

    def test_wrong_page_count_is_mismatch(self):
        observation = {"sha256": SHA_A, "bytes": 10, "pages": 3}
        self.assertEqual(verify_sources.verdict_for_observation(SHA_A, 10, 4, observation), "mismatch")

    def test_no_observation_returns_none(self):
        self.assertIsNone(verify_sources.verdict_for_observation(SHA_A, 10, 3, None))


class RecordedObservationsTest(unittest.TestCase):
    def test_every_observation_matches_its_card(self):
        cards = {
            card["key"]: card
            for card in build_verification.gather_card_data()
            if card["key"] is not None
        }
        for observation in load_observations():
            key = observation["key"]
            self.assertIn(key, cards, key + " must have a card")
            path = os.path.join(ROOT, "sources", cards[key]["file"])
            fields, _ = build_verification.parse_card_front_matter(path)
            self.assertEqual(fields["sha256"], observation["sha256"], key + " hash must equal the recorded download")
            self.assertEqual(fields["bytes"], observation["bytes"], key + " byte count must equal the recorded download")
            self.assertEqual(fields["pages"], observation["pages"], key + " page count must equal the recorded download")
            self.assertTrue(fields.get("verification_method"), key + " must name the method")
            self.assertEqual(
                fields.get("verification_method"),
                observation.get("method"),
                key + " must name the method recorded in external-observations.json",
            )

    def test_state_marks_recorded_cards_ok_external(self):
        with open(STATE, "r", encoding="utf-8") as handle:
            verdicts = {entry["key"]: entry["verdict"] for entry in json.load(handle)["cards"]}
        for observation in load_observations():
            self.assertEqual(verdicts.get(observation["key"]), "ok-external", observation["key"] + " must be ok-external in the state file")

    def test_verdict_function_reads_the_recorded_file(self):
        observation = load_observations()[0]
        result = verify_sources.verify_key(observation["key"])
        self.assertEqual(result["verdict"], "ok-external")
        self.assertEqual(result["computed_sha"], observation["sha256"])


if __name__ == "__main__":
    unittest.main()
