import json
from pathlib import Path
from our_class import Class


class Classes:
    def __init__(self, data_file="classes.json"):
        self.class_list = []
        self.data_file = Path(data_file)

    def add_class(self, cl):
        self.class_list.append(cl)
        self.save_classes()

    def remove_class(self, index):
        """Remove using a zero-based list index."""
        if not 0 <= index < len(self.class_list):
            raise IndexError("Class does not exist.")
        self.class_list.pop(index)
        self.save_classes()

    def update_class(self, selected_class, field, value):
        setters = {
            "course_name": selected_class.set_course_name,
            "course_code": selected_class.set_course_code,
            "days": selected_class.set_days,
            "time": selected_class.set_time,
            "location": selected_class.set_location,
        }
        if field not in setters:
            raise ValueError(f"Unknown field: {field}")
        setters[field](value)
        self.save_classes()

    def save_classes(self):
        data = [item.to_dict() for item in self.class_list]
        self.data_file.write_text(json.dumps(data, indent=4), encoding="utf-8")

    def load_classes(self):
        if not self.data_file.exists():
            self.data_file.write_text("[]", encoding="utf-8")
            return
        try:
            data = json.loads(self.data_file.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            data = []
        self.class_list = [
            Class(
                item["course_name"], item["course_code"], item["days"],
                item["time"], item["location"]
            )
            for item in data
        ]
