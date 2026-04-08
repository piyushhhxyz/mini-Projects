"""
Tests for the three-stage program.
  Test 1: Verify stage_1 prints "hello world"
  Test 2: Verify stage_2 prints "stage 2"
  Test 3: Run stage_3 infinite loop — never ends
"""

import io
import sys
import os
import unittest
from unittest.mock import patch

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from stages import stage_1, stage_2, stage_3


class TestStages(unittest.TestCase):

    # ---- Stage 1: prints "hello world" ----
    def test_stage_1_prints_hello_world(self):
        with patch("sys.stdout", new_callable=io.StringIO) as mock_out:
            stage_1()
            self.assertEqual(mock_out.getvalue().strip(), "hello world")

    # ---- Stage 2: prints "stage 2" ----
    def test_stage_2_prints_stage_2(self):
        with patch("sys.stdout", new_callable=io.StringIO) as mock_out:
            stage_2()
            self.assertEqual(mock_out.getvalue().strip(), "stage 2")

    # ---- Stage 3: infinite loop keeps printing "infinite" ----
    def test_stage_3_prints_infinite_continuously(self):
        """Run stage_3 — this test never ends."""
        stage_3()


if __name__ == "__main__":
    unittest.main()
