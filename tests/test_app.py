
import unittest

from src.app import greet


class TestApplication(unittest.TestCase):

    def test_greet_github(self):
        self.assertEqual(
            greet("GitHub"),
            "Hello, GitHub!"
        )

    def test_greet_developer(self):
        self.assertEqual(
            greet("Developer"),
            "Hello, Developer!"
        )


if __name__ == "__main__":
    unittest.main()

# Path filter experiment: test change.
