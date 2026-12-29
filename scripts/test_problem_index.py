import unittest
from build_problem_index import parse,render,START,END
ROW="| [0001-two-sum](https://github.com/zimiDev/leetcode_solutions/tree/main/0001-two-sum/) | Easy |"
class TestIndex(unittest.TestCase):
    def test_deduplicate(self):
        data=parse(f"{START}\n## Array\n{ROW}\n## Hash Table\n{ROW}\n{END}")
        self.assertEqual(len(data),1)
        self.assertEqual(data["0001-two-sum"]["topics"],{"Array","Hash Table"})
        self.assertIn("1 unique problems",render(data))
    def test_conflict(self):
        with self.assertRaises(ValueError):parse(f"{START}\n## Array\n{ROW}\n## Hash Table\n{ROW.replace('Easy','Hard')}\n{END}")
    def test_bad_input(self):
        with self.assertRaises(ValueError):parse("unrecognized")
if __name__=="__main__":unittest.main()
