class Class:
    def __init__(self, course_name, course_code, days, time, location):
        self.course_name = course_name
        self.course_code = course_code
        self.days = days.upper()
        self.time = time
        self.location = location

    def to_dict(self):
        return {
            "course_name": self.course_name,
            "course_code": self.course_code,
            "days": self.days,
            "time": self.time,
            "location": self.location,
        }

    def to_string(self):
        return (
            f"Course: {self.course_name}\nCourse code: {self.course_code}\n"
            f"Days: {self.days}\nTime: {self.time}\nLocation: {self.location}"
        )

    def set_course_name(self, value):
        self.course_name = value

    def set_course_code(self, value):
        self.course_code = value

    def set_days(self, value):
        self.days = value.upper()

    def set_time(self, value):
        self.time = value

    def set_location(self, value):
        self.location = value
