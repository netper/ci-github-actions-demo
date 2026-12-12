import unittest
from main import format_status


class TestGitHubStatus(unittest.TestCase):

    def test_success_status(self):
        result = format_status(200)
        self.assertEqual(result, "GitHub API status: 200")

    def test_error_status(self):
        result = format_status(404)
        self.assertEqual(result, "GitHub API status: 404")


if __name__ == "__main__":
    unittest.main()
