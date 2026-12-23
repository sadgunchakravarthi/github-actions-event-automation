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

    def test_greet_multiword_name(self):
        self.assertEqual(
            greet("GitHub Actions"),
            "Hello, GitHub Actions!"
        )
    def test_greet_name_with_apostrophe(self):
        self.assertEqual(
            greet("O'Connor"),
            "Hello, O'Connor!"
        )
    def test_greet_unicode_name(self):
        self.assertEqual(
            greet("José"),
            "Hello, José!"
        )
if __name__ == "__main__":
    unittest.main()