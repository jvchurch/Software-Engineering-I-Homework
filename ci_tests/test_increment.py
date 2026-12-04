import unittest

from sample.simple import add_one


class IncrementTests(unittest.TestCase):
    def test_positive_integer(self):
        self.assertEqual(add_one(4), 5)

    def test_zero(self):
        self.assertEqual(add_one(0), 1)

    def test_negative_integer(self):
        self.assertEqual(add_one(-3), -2)

    def test_fraction(self):
        self.assertEqual(add_one(0.5), 1.5)

    def test_large_integer(self):
        self.assertEqual(add_one(2**53), 9007199254740993)
