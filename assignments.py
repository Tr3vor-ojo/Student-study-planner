import json
from pathlib import Path
from assignment import Assignment


class Assignments:
    def __init__(self, data_file="assignments.json"):
        self.assignment_list = []
        self.data_file = Path(data_file)

    def add_assignment(self, assignment):
        self.assignment_list.append(assignment)
        self.save_assignments()

    def remove_assignment(self, index):
        """Remove using a zero-based list index."""
        if not 0 <= index < len(self.assignment_list):
            raise IndexError("Assignment does not exist.")
        self.assignment_list.pop(index)
        self.save_assignments()

    def update_assignment(self, assignment, field, value):
        allowed = {"title", "course", "due_date", "priority", "completed_status"}
        if field not in allowed:
            raise ValueError(f"Unknown field: {field}")
        if field == "priority":
            value = value.upper()
        if field == "completed_status":
            value = bool(value)
        setattr(assignment, field, value)
        self.save_assignments()

    def save_assignments(self):
        data = [item.to_dict() for item in self.assignment_list]
        self.data_file.write_text(json.dumps(data, indent=4), encoding="utf-8")

    def load_assignments(self):
        if not self.data_file.exists():
            self.data_file.write_text("[]", encoding="utf-8")
            return
        try:
            data = json.loads(self.data_file.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            data = []
        self.assignment_list = [
            Assignment(
                item["title"], item["course"], item["due_date"],
                item["priority"], item.get("completed_status", False)
            )
            for item in data
        ]
