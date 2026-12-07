"""Tests for greeting behavior."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from greeter.greet import greet  # pylint: disable=wrong-import-position


class GreetTests(unittest.TestCase):
    """Tests for the greet function."""

    def test_greet_returns_hello(self):
        """The function returns the default greeting."""
        self.assertEqual(greet("Ada"), "Hello, !")

    def test_greet_returns_same_default_for_another_name(self):
        """The function returns the default greeting for any name."""
        self.assertEqual(greet("Grace"), "Hello, !")


if __name__ == "__main__":
    unittest.main()
