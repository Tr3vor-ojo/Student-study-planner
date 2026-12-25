class Assignment:
    def __init__(self, title, course, due_date, priority, completed_status=False):
        self.title = title
        self.course = course
        self.due_date = due_date
        self.priority = str(priority).upper()
        self.completed_status = completed_status

    def to_dict(self):
        return {
            "title": self.title,
            "course": self.course,
            "due_date": self.due_date,
            "priority": self.priority,
            "completed_status": self.completed_status,
        }

    def to_string(self):
        return (
            f"Title: {self.title}\nCourse: {self.course}\n"
            f"Due date: {self.due_date}\nPriority: {self.priority}\n"
            f"Completed: {'Yes' if self.completed_status else 'No'}"
        )

    def set_priority(self, value):
        self.priority = value.upper()

    def set_title(self, value):
        self.title = value

    def set_course(self, value):
        self.course = value

    def set_due_date(self, value):
        self.due_date = value

    def set_completed_status(self, value):
        self.completed_status = bool(value)
