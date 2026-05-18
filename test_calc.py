import unittest
import calc


# All unittests must have test_ prefix!!!
class TestCalc(unittest.TestCase):
    def test_add(self):
        result = calc.add(10, 20)
        self.assertEqual(result, 30)


    def test_add_negative(self):
        result = calc.add(-10, -20)
        self.assertEqual(result, -30)
