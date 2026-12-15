"""Tests for dd_agent.cli helpers — no network, no API key.

Run from the repository root:
    python3 -m unittest discover -s tests -v
"""

import unittest

from dd_agent.cli import _slug, main


class TestSlug(unittest.TestCase):
    def test_ticker(self):
        self.assertEqual(_slug("JUP"), "jup")

    def test_name_with_spaces_and_parens(self):
        self.assertEqual(_slug("Jupiter (JUP)"), "jupiter-jup")

    def test_empty_falls_back(self):
        self.assertEqual(_slug("!!!"), "token")


class TestCliHelp(unittest.TestCase):
    def test_help_exits_zero_without_network(self):
        with self.assertRaises(SystemExit) as ctx:
            main(["--help"])
        self.assertEqual(ctx.exception.code, 0)


if __name__ == "__main__":
    unittest.main()
