import unittest

from sync_notion import is_solved

TEMPLATE = "# 1. T\n\n## Solution\n\n### 1.\n\n```Python\n\n```\n"
SOLVED = "### 1. DP\n\n```Python\nclass Solution: pass\n```\n"
TLE = "### 1. Brute Force\n\n> Time Limit Exceeded\n\n```Python\nclass Solution: pass\n```\n"
WRONG = "### 1. Greedy\n\n> my intial attempt and it was a wrong answer\n\n```Python\nx = 1\n```\n"
WIP = "### 2. Work In Progress\n\n```Python\nx = 1\n```\n"


class IsSolvedTest(unittest.TestCase):
    def test_empty_template(self):
        self.assertFalse(is_solved(TEMPLATE))

    def test_working_solution(self):
        self.assertTrue(is_solved(SOLVED))

    def test_only_failed_attempts(self):
        self.assertFalse(is_solved(TLE + WRONG + WIP))

    def test_failed_then_working(self):
        self.assertTrue(is_solved(TLE + SOLVED))


if __name__ == "__main__":
    unittest.main()
