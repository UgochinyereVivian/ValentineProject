class TestStudentSystem(unittest.TestCase):

    def test_student_creation(self):
        student = Student(1, "Ada")
        self.assertEqual(student.name, "Ada")

    def test_course_enrollment(self):
        student = Student(1, "Ada")
        course = Course("Math")
        student.enroll(course)
        self.assertIn(course, student.courses)

    def test_grade_assignment(self):
        student = Student(1, "Ada")
        course = Course("Math")
        student.enroll(course)
        student.assign_grade(course, 90)
        self.assertEqual(student.grades["Math"], 90)

    def test_invalid_student_name(self):
        with self.assertRaises(ValueError):
            Student(2, "")