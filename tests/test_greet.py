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


if __name__ == "__main__":
    unittest.main()
