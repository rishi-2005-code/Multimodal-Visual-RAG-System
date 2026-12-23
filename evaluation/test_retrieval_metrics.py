import unittest
from retrieval_metrics import score

class RetrievalTests(unittest.TestCase):
    def test_perfect(self):
        result = score(["a","b"], {"a","b"}, 2)
        self.assertEqual(result, {"precision":1,"recall":1,"mrr":1,"ndcg":1})
    def test_duplicates(self):
        self.assertEqual(score(["a","a"],{"a","b"},2)["recall"],.5)
    def test_miss(self):
        self.assertEqual(score(["z"],{"a"},1)["ndcg"],0)
    def test_truncated(self):
        self.assertEqual(score(["z","a"],{"a"},1)["mrr"],0)
    def test_invalid(self):
        for relevant,k in ((set(),1),({"a"},0)):
            with self.assertRaises(ValueError):
                score([],relevant,k)

if __name__ == "__main__":
    unittest.main()
