import unittest
from services import calculate_grade


class TestGradeCalculation(unittest.TestCase):
    """Test cases covering normal, boundary, and invalid mark inputs.

    Grade Thresholds Tested:
        A: 85.0 - 100.0
        B: 70.0 - 84.9
        C: 55.0 - 69.9
        D: 50.0 - 54.9
        F: 0.0  - 49.9
    """

    def test_normal_values(self) -> None:
        """Verify standard mid-range marks return expected letter grades."""
        self.assertEqual(calculate_grade(92), "A")
        self.assertEqual(calculate_grade(77.5), "B")
        self.assertEqual(calculate_grade(62), "C")
        self.assertEqual(calculate_grade(52), "D")
        self.assertEqual(calculate_grade(25), "F")

    def test_boundary_values(self) -> None:
        """Verify exact threshold boundaries and endpoints (0 and 100)."""
        self.assertEqual(calculate_grade(100.0), "A")
        self.assertEqual(calculate_grade(85.0), "A")
        self.assertEqual(calculate_grade(84.9), "B")
        self.assertEqual(calculate_grade(70.0), "B")
        self.assertEqual(calculate_grade(69.9), "C")
        self.assertEqual(calculate_grade(55.0), "C")
        self.assertEqual(calculate_grade(54.9), "D")
        self.assertEqual(calculate_grade(50.0), "D")
        self.assertEqual(calculate_grade(49.9), "F")
        self.assertEqual(calculate_grade(0.0), "F")

    def test_invalid_values(self) -> None:
        """Verify out-of-range and non-numeric inputs raise ValueError."""
        with self.assertRaises(ValueError):
            calculate_grade(-0.1)
        with self.assertRaises(ValueError):
            calculate_grade(100.1)
        with self.assertRaises(ValueError):
            calculate_grade("85")  # type: ignore[arg-type]
        with self.assertRaises(ValueError):
            calculate_grade(True)  # type: ignore[arg-type]


if __name__ == "__main__":
    unittest.main()