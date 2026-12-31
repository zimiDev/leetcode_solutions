"""Independent smoke/regression cases for synced LeetCode solutions."""
import math
import runpy
import unittest
from pathlib import Path
from typing import List

ROOT = Path(__file__).resolve().parents[1]

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val, self.left, self.right = val, left, right

def solution(slug):
    return runpy.run_path(str(ROOT / slug / f"{slug}.py"),
                          init_globals={"List": List, "math": math, "TreeNode": TreeNode})["Solution"]()

class SolutionTests(unittest.TestCase):
    def test_two_sum(self):
        self.assertEqual(solution("0001-two-sum").twoSum([3,3],6), [0,1])

    def test_parentheses(self):
        s=solution("0020-valid-parentheses")
        self.assertTrue(s.isValid("{[]}"))
        self.assertFalse(s.isValid("([)]"))

    def test_last_word(self):
        self.assertEqual(solution("0058-length-of-last-word").lengthOfLastWord("  hello world  "),5)

    def test_same_tree(self):
        s=solution("0100-same-tree")
        self.assertTrue(s.isSameTree(TreeNode(1),TreeNode(1)))
        self.assertFalse(s.isSameTree(TreeNode(1, TreeNode(2)),TreeNode(1,None,TreeNode(2))))

    def test_path_sum(self):
        s=solution("0112-path-sum")
        self.assertTrue(s.hasPathSum(TreeNode(5,TreeNode(-2)),3))
        self.assertFalse(s.hasPathSum(TreeNode(5,TreeNode(-2)),5))

    def test_add_digits(self):
        s=solution("0258-add-digits")
        for x,y in [(0,0),(38,2),(999,9)]:
            self.assertEqual(s.addDigits(x),y)

    def test_move_zeroes(self):
        nums=[0,-1,0,3,2]
        solution("0283-move-zeroes").moveZeroes(nums)
        self.assertEqual(nums,[-1,3,2,0,0])

    def test_power_of_three(self):
        s=solution("0326-power-of-three")
        for n,v in [(0,False),(27,True),(45,False),(1162261467,True)]:
            self.assertEqual(s.isPowerOfThree(n),v)

    def test_power_of_four(self):
        s=solution("0342-power-of-four")
        for n,v in [(0,False),(1,True),(8,False),(64,True)]:
            self.assertEqual(s.isPowerOfFour(n),v)

    def test_reverse_string(self):
        chars=list("abcde")
        solution("0344-reverse-string").reverseString(chars)
        self.assertEqual(chars,list("edcba"))

    def test_reverse_vowels(self):
        self.assertEqual(solution("0345-reverse-vowels-of-a-string").reverseVowels("IceCreAm"),"AceCreIm")

    def test_fizz_buzz(self):
        s=solution("0412-fizz-buzz")
        self.assertEqual(s.fizzBuzz(15)[-1],"FizzBuzz")
        self.assertEqual(s.fizzBuzz(3),["1","2","Fizz"])

    def test_flowers(self):
        s=solution("0605-can-place-flowers")
        self.assertTrue(s.canPlaceFlowers([1,0,0,0,1],1))
        self.assertFalse(s.canPlaceFlowers([1,0,0,0,1],2))

    def test_maximum_product(self):
        self.assertEqual(solution("0628-maximum-product-of-three-numbers").maximumProduct([-10,-10,1,3,2]),300)

    def test_morse(self):
        self.assertEqual(solution("0804-unique-morse-code-words").uniqueMorseRepresentations(["gin","zen","gig","msg"]),2)

    def test_gcd_strings(self):
        s=solution("1071-greatest-common-divisor-of-strings")
        self.assertEqual(s.gcdOfStrings("ABABAB","ABAB"),"AB")
        self.assertEqual(s.gcdOfStrings("LEET","CODE"),"")

    def test_merge_strings(self):
        self.assertEqual(solution("1768-merge-strings-alternately").mergeAlternately("ab","pqrs"),"apbqrs")

    def test_uniform_parity(self):
        s=solution("3875-construct-uniform-parity-array-i")
        for nums in ([1],[2,4],[1,2,3]):
            self.assertTrue(s.uniformArray(list(nums)))

    def test_stable_index(self):
        s=solution("3903-smallest-stable-index-i")
        for nums,k in [([5],0),([1,3,2],0),([9,1,4],1),([1,1,1],0)]:
            expected=next((i for i in range(len(nums)) if max(nums[:i+1])-min(nums[i:])<=k),-1)
            self.assertEqual(s.firstStableIndex(nums,k),expected)
