import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from greeter.greet import greet


class GreetTests(unittest.TestCase):
    def test_greet_returns_hello(self):
        self.assertEqual(greet("Ada"), "Hello, !")


if __name__ == "__main__":
    unittest.main()
