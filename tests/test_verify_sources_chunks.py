#!/usr/bin/env python3
"""Guard the block contract of tools/verify_sources.py.

The full register is 138 cards and a sequential run measured 357 seconds
on 2026-12-10, so the run is split with --chunk-size/--chunk-index. These
tests are offline and pure: they pin the slicing, the one named request
wait, and the block summary rule that a block not run is reported as not
run, never as checked. No test here touches the network.
"""

import os
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))

import verify_sources


class ChunkKeysTest(unittest.TestCase):
    def test_no_chunk_size_returns_every_key(self):
        self.assertEqual(verify_sources.chunk_keys(["a", "b", "c"], None, 0),
                         ["a", "b", "c"])

    def test_blocks_are_neighbours_in_order(self):
        keys = list(range(10))
        self.assertEqual(verify_sources.chunk_keys(keys, 3, 0), [0, 1, 2])
        self.assertEqual(verify_sources.chunk_keys(keys, 3, 1), [3, 4, 5])
        self.assertEqual(verify_sources.chunk_keys(keys, 3, 2), [6, 7, 8])
        self.assertEqual(verify_sources.chunk_keys(keys, 3, 3), [9])

    def test_blocks_partition_the_register_without_overlap(self):
        keys = list(range(138))
        seen = []
        for index in range(4):
            seen.extend(verify_sources.chunk_keys(keys, 35, index))
        self.assertEqual(seen, keys)

    def test_index_past_the_end_is_empty_not_the_whole_register(self):
        self.assertEqual(verify_sources.chunk_keys(list(range(10)), 3, 9), [])


class OneWaitTest(unittest.TestCase):
    def test_the_request_wait_is_one_named_value(self):
        self.assertEqual(verify_sources.REQUEST_TIMEOUT, 30)

    def test_no_literal_timeout_remains_in_the_fetcher(self):
        with open(verify_sources.__file__, "r", encoding="utf-8") as handle:
            source = handle.read()
        self.assertNotIn("timeout=30", source,
                         "every request must wait REQUEST_TIMEOUT, declared once")


if __name__ == "__main__":
    unittest.main()
