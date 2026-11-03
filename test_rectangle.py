import unittest

import rectangle


class RectangleTestCase(unittest.TestCase):
    def test_area_3_5(self):
        res = rectangle.area(3, 5)
        self.assertEqual(res, 15)

    def test_area_square_sides(self):
        res = rectangle.area(10, 10)
        self.assertEqual(res, 100)

    def test_area_zero_side(self):
        res = rectangle.area(10, 0)
        self.assertEqual(res, 0)

    def test_area_swap_sides(self):
        self.assertEqual(rectangle.area(4, 7), rectangle.area(7, 4))

    def test_area_float_sides(self):
        res = rectangle.area(1.5, 4)
        self.assertAlmostEqual(res, 6.0)

    def test_area_negative_side(self):
        with self.assertRaises(ValueError):
            rectangle.area(-3, 5)

    def test_area_string_side(self):
        with self.assertRaises(TypeError):
            rectangle.area("3", 5)

    def test_perimeter_2_5(self):
        res = rectangle.perimeter(2, 5)
        self.assertEqual(res, 14)

    def test_perimeter_square_sides(self):
        res = rectangle.perimeter(10, 10)
        self.assertEqual(res, 40)

    def test_perimeter_zero_sides(self):
        res = rectangle.perimeter(0, 0)
        self.assertEqual(res, 0)

    def test_perimeter_float_sides(self):
        res = rectangle.perimeter(1.5, 2.5)
        self.assertAlmostEqual(res, 8.0)
