import unittest

import triangle


class TriangleTestCase(unittest.TestCase):
    def test_area_3_6(self):
        res = triangle.area(3, 6)
        self.assertEqual(res, 9)

    def test_area_odd_result(self):
        res = triangle.area(5, 3)
        self.assertAlmostEqual(res, 7.5)

    def test_area_zero_height(self):
        res = triangle.area(5, 0)
        self.assertEqual(res, 0)

    def test_area_negative_side(self):
        with self.assertRaises(ValueError):
            triangle.area(-3, 6)

    def test_perimeter_3_5_6(self):
        res = triangle.perimeter(3, 5, 6)
        self.assertEqual(res, 14)

    def test_perimeter_equilateral(self):
        res = triangle.perimeter(4, 4, 4)
        self.assertEqual(res, 12)

    def test_perimeter_float_sides(self):
        res = triangle.perimeter(1.5, 2.5, 3)
        self.assertAlmostEqual(res, 7.0)

    def test_perimeter_impossible_triangle(self):
        # стороны 1, 2, 10 не образуют треугольник: 1 + 2 < 10
        with self.assertRaises(ValueError):
            triangle.perimeter(1, 2, 10)
