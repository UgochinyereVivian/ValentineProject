class Course:
    def __init__(self, code, name):
        if not code or not name:
            raise ValueError("Invalid course data")

        self._code = code
        self._name = name

    def get_code(self):
        return self._code

    def get_name(self):
        return self._name