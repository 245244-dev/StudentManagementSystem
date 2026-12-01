import unittest
from services import calculate_grade


class GradeCalculationTests(unittest.TestCase):
    def test_normal_values(self):
        self.assertEqual(calculate_grade(95), "A")
        self.assertEqual(calculate_grade(85), "B")
        self.assertEqual(calculate_grade(75), "C")
        self.assertEqual(calculate_grade(65), "D")
        self.assertEqual(calculate_grade(40), "F")

    def test_boundaries(self):
        self.assertEqual(calculate_grade(90), "A")
        self.assertEqual(calculate_grade(80), "B")
        self.assertEqual(calculate_grade(70), "C")
        self.assertEqual(calculate_grade(60), "D")
        self.assertEqual(calculate_grade(0), "F")
        self.assertEqual(calculate_grade(100), "A")

    def test_invalid_values(self):
        for mark in (-1, 101, "eighty", None, True):
            with self.subTest(mark=mark):
                with self.assertRaises(ValueError):
                    calculate_grade(mark)


if __name__ == "__main__":
    unittest.main()
