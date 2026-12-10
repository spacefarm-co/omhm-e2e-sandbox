import unittest

from calc import add, neg


class AddTest(unittest.TestCase):
    def test_add(self):
        self.assertEqual(add(2, 3), 5)


class NegTest(unittest.TestCase):
    def test_neg_positive(self):
        self.assertEqual(neg(3), -3)

    def test_neg_negative(self):
        self.assertEqual(neg(-3), 3)

    def test_neg_zero(self):
        self.assertEqual(neg(0), 0)


if __name__ == "__main__":
    unittest.main()
