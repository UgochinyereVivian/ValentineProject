class Student:
    def __init__(self, student_id, name):
        if not name:
            raise ValueError("Name cannot be empty")

        self._id = student_id
        self._name = name
        self._courses = {}

    def get_id(self):
        return self._id

    def get_name(self):
        return self._name

    # Internal use only (called by system)
    def _enroll(self, course):
        if course in self._courses:
            raise ValueError("Already enrolled in course")
        self._