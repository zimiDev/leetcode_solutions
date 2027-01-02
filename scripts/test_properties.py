"""Deterministic property checks; synced solution files are not modified."""
import random
import unittest
from test_solutions import solution

class PropertyTests(unittest.TestCase):
    def test_two_sum_valid_indices(self):
        rng = random.Random(2027)
        solver = solution("0001-two-sum")
        for _ in range(100):
            nums = rng.sample(range(-100, 100), 10)
            i, j = rng.sample(range(len(nums)), 2)
            target = nums[i] + nums[j]
            a, b = solver.twoSum(nums, target)
            self.assertNotEqual(a, b)
            self.assertTrue(0 <= a < len(nums) and 0 <= b < len(nums))
            self.assertEqual(nums[a] + nums[b], target)

    def test_move_zeroes_stable(self):
        rng = random.Random(2027)
        solver = solution("0283-move-zeroes")
        for length in range(51):
            nums = [rng.randrange(-2, 3) for _ in range(length)]
            expected = [x for x in nums if x] + [0] * nums.count(0)
            solver.moveZeroes(nums)
            self.assertEqual(nums, expected)

    def test_reverse_twice(self):
        solver = solution("0344-reverse-string")
        for text in ("", "a", "algorithm", "abba", "Uzbekistan", "🙂abc"):
            chars = list(text)
            solver.reverseString(chars)
            self.assertEqual(chars, list(reversed(text)))
            solver.reverseString(chars)
            self.assertEqual(chars, list(text))
