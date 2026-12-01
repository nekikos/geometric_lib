import math
import unittest

import circle


class CircleTestCase(unittest.TestCase):
    def test_area_radius_1(self):
        res = circle.area(1)
        self.assertAlmostEqual(res, math.pi)

    def test_area_radius_3(self):
        res = circle.area(3)
        self.assertAlmostEqual(res, 28.27, places=2)

    def test_area_float_radius(self):
        res = circle.area(0.5)
        self.assertAlmostEqual(res, 0.7854, places=4)

    def test_area_zero_radius(self):
        res = circle.area(0)
        self.assertEqual(res, 0)

    def test_area_negative_radius(self):
        with self.assertRaises(ValueError):
            circle.area(-1)

    def test_area_string_radius(self):
        with self.assertRaises(TypeError):
            circle.area("3")

    def test_perimeter_radius_1(self):
        res = circle.perimeter(1)
        self.assertAlmostEqual(res, 2 * math.pi)

    def test_perimeter_radius_3(self):
        res = circle.perimeter(3)
        self.assertAlmostEqual(res, 18.85, places=2)

    def test_perimeter_zero_radius(self):
        res = circle.perimeter(0)
        self.assertEqual(res, 0)

    def test__zero_radius2(self):
        res = circle.perimeter(5)
        self.assertEqual(res, 0)

