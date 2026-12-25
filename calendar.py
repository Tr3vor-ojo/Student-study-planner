class Calendar:
    DAYS = ("MON", "TUE", "WED", "THU", "FRI", "SAT", "SUN")

    def __init__(self, classes):
        self.classes = classes

    def build_schedule(self):
        schedule = {day: [] for day in self.DAYS}
        for course in self.classes.class_list:
            for day in course.days.split(","):
                day = day.strip().upper()
                if day in schedule:
                    schedule[day].append(course)
        return schedule

    def view_calendar(self):
        """Console version retained for anyone still using the terminal interface."""
        schedule = self.build_schedule()
        for day, courses in schedule.items():
            if courses:
                print(f"\\n{day}")
                for course in courses:
                    print(f"{course.course_name} ({course.time})")
