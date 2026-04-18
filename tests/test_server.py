"""
Smoke tests for the dev MCP.

These test the prompt-wrapping logic directly (no MCP transport / no
client needed). Run with:
    pytest tests/
or
    python -m unittest discover tests/
"""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

# Make the mcp_dev package importable when running tests from project root.
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "mcp_dev"))

from src.modes import MODES, describe_modes  # noqa: E402
from src.prompt_templates import (  # noqa: E402
    DEV_MODE_SYSTEM_PROMPT,
    WRAPPERS,
    architect,
    broaden,
    debug_holistic,
    explore,
    open_ended,
    senior_review,
)


RAW = "fix the bug in saveRecord()"


class TestWrappers(unittest.TestCase):
    """Every wrapper must (a) include the raw prompt and (b) add broadening framing."""

    def test_broaden_preserves_request(self):
        out = broaden(RAW)
        self.assertIn(RAW, out)
        self.assertIn("THE REQUEST:", out)
        self.assertIn("xhigh effort", out.lower())
        self.assertIn("also noted", out.lower())

    def test_senior_review_has_role_framing(self):
        out = senior_review(RAW)
        self.assertIn("senior engineer", out.lower())
        self.assertIn("end-to-end", out.lower())
        self.assertIn(RAW, out)

    def test_architect_has_role_framing(self):
        out = architect(RAW)
        self.assertIn("architect", out.lower())
        self.assertIn("trade-offs", out.lower())
        self.assertIn(RAW, out)

    def test_explore_is_open_ended(self):
        out = explore(RAW)
        self.assertIn("open-ended", out.lower())
        self.assertIn("questions worth asking next", out.lower())

    def test_debug_holistic_widens_scope(self):
        out = debug_holistic(RAW)
        self.assertIn("class of bug", out.lower())
        self.assertIn("local", out.lower())
        self.assertIn("structural", out.lower())

    def test_open_ended_adds_commentary_request(self):
        out = open_ended(RAW)
        self.assertIn("open-ended", out.lower())
        self.assertIn("surface", out.lower())


class TestRegistry(unittest.TestCase):
    """The WRAPPERS registry and the MODES registry must stay in sync."""

    def test_registry_and_modes_in_sync(self):
        self.assertEqual(set(WRAPPERS.keys()), set(MODES.keys()))

    def test_all_wrappers_callable(self):
        for name, fn in WRAPPERS.items():
            with self.subTest(mode=name):
                out = fn(RAW)
                self.assertIsInstance(out, str)
                self.assertIn(RAW, out)

    def test_describe_modes_lists_every_mode(self):
        desc = describe_modes()
        for name in MODES:
            self.assertIn(name, desc)


class TestSystemPrompt(unittest.TestCase):
    """The reusable system prompt must include the key behavioural rules."""

    def test_system_prompt_has_core_instructions(self):
        p = DEV_MODE_SYSTEM_PROMPT.lower()
        for keyword in [
            "dev mode",
            "read between the lines",
            "generalise",
            "flag what you added",
            "xhigh effort",
            "precision is requested",
        ]:
            with self.subTest(keyword=keyword):
                self.assertIn(keyword, p)


if __name__ == "__main__":
    unittest.main()
