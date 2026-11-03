import unittest

import square


class SquareTestCase(unittest.TestCase):
    def test_area_side_3(self):
        res = square.area(3)
        self.assertEqual(res, 9)

    def test_area_side_1(self):
        res = square.area(1)
        self.assertEqual(res, 1)

    def test_area_float_side(self):
        res = square.area(2.5)
        self.assertAlmostEqual(res, 6.25)

    def test_area_zero_side(self):
        res = square.area(0)
        self.assertEqual(res, 0)

    def test_area_big_side(self):
        res = square.area(10 ** 6)
        self.assertEqual(res, 10 ** 12)

    def test_area_negative_side(self):
        with self.assertRaises(ValueError):
            square.area(-3)

    def test_perimeter_side_3(self):
        res = square.perimeter(3)
        self.assertEqual(res, 12)

    def test_perimeter_float_side(self):
        res = square.perimeter(2.5)
        self.assertAlmostEqual(res, 10.0)

    def test_perimeter_zero_side(self):
        res = square.perimeter(0)
        self.assertEqual(res, 0)
