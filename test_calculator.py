
import unittest

from calculator import add, subtract, multiply


class TestCalculator(unittest.TestCase):

    def test_addition(self):
        self.assertEqual(add(34, 56), 90)

    def test_subtraction(self):
        self.assertEqual(subtract(34, 5), 29)

    def test_multiplication(self):
        self.assertEqual(multiply(6, 7), 42)


if __name__ == "__main__":
    unittest.main()
