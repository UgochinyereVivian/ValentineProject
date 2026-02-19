class Course:
    def __init__(self, course_name):
        self.course_name = course_name


class Student:
    def __init__(self, student_id, name):
        if not name:
            raise ValueError("Name cannot be empty")

        self.student_id = student_id
        self.name = name
        self.courses = []
        self.grades = {}

    def enroll(self, course):
        if course not in self.courses:
            self.courses.append(course)

    def assign_grade(self, course, grade):
        if course in self.courses:
            self.grades[course.course_name] = grade