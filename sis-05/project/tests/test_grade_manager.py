
import unittest
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from main import add_student, calculate_average

class TestGradeManager(unittest.TestCase):

    def test_calculate_average(self):
        grades = [80, 90, 100]
        result = calculate_average(grades)
        self.assertEqual(result, 90)

    def test_add_student(self):
        students = {}
        result = add_student(students, 1, "Alex", [80, 90])

        self.assertEqual(result["name"], "Alex")
        self.assertEqual(result["grades"], [80, 90])

    def test_empty_grades(self):
        with self.assertRaises(ValueError):
            calculate_average([])

    def test_duplicate_student_id(self):
        students = {}
        add_student(students, 1, "Alex", [80, 90])

        with self.assertRaises(ValueError):
            add_student(students, 1, "John", [70, 80])


if __name__ == "__main__":
    unittest.main()
