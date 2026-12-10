import unittest

from calc import add, mul


class AddTest(unittest.TestCase):
    def test_add(self):
        self.assertEqual(add(2, 3), 5)


class MulTest(unittest.TestCase):
    def test_mul_positive(self):
        self.assertEqual(mul(2, 3), 6)

    def test_mul_zero(self):
        self.assertEqual(mul(0, 5), 0)

    def test_mul_negative(self):
        self.assertEqual(mul(-2, 3), -6)
        self.assertEqual(mul(-2, -3), 6)


if __name__ == "__main__":
    unittest.main()
