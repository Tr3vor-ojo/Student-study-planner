import tkinter as tk
from tkinter import ttk, messagebox

from assignment import Assignment
from assignments import Assignments
from our_class import Class
from classes import Classes
from calendar import Calendar


ass = Assignments()
ass.load_assignments()

cla = Classes()
cla.load_classes()

cal = Calendar(cla)


root = tk.Tk()
root.title("Student Study Planner")
root.geometry("1180x760")
root.minsize(950, 620)
root.configure(bg="#f4f5f7")

style = ttk.Style()
style.theme_use("clam")
style.configure("Treeview", rowheight=30, font=("Segoe UI", 10))
style.configure("Treeview.Heading", font=("Segoe UI", 10, "bold"))
style.configure("TButton", font=("Segoe UI", 10), padding=7)
style.configure("TLabel", background="#f4f5f7", font=("Segoe UI", 10))
style.configure("Header.TLabel", font=("Segoe UI", 20, "bold"))
style.configure("Sub.TLabel", font=("Segoe UI", 11), foreground="#555")

sidebar = tk.Frame(root, bg="#202938", width=220)
sidebar.pack(side="left", fill="y")
sidebar.pack_propagate(False)

content = tk.Frame(root, bg="#f4f5f7", padx=28, pady=24)
content.pack(side="right", fill="both", expand=True)

def clear_content():
    for widget in content.winfo_children():
        widget.destroy()

def page_heading(title, subtitle=""):
    ttk.Label(content, text=title, style="Header.TLabel").pack(anchor="w")
    if subtitle:
        ttk.Label(content, text=subtitle, style="Sub.TLabel").pack(anchor="w", pady=(5, 18))
    else:
        tk.Frame(content, bg="#f4f5f7", height=18).pack()

def make_tree(parent, columns, headings, widths=None):
    frame = ttk.Frame(parent)
    frame.pack(fill="both", expand=True, pady=(12, 0))
    tree = ttk.Treeview(frame, columns=columns, show="headings", selectmode="browse")
    for i, (column, heading) in enumerate(zip(columns, headings)):
        tree.heading(column, text=heading)
        tree.column(column, width=(widths[i] if widths else 150), anchor="w")
    scroll = ttk.Scrollbar(frame, orient="vertical", command=tree.yview)
    tree.configure(yscrollcommand=scroll.set)
    tree.pack(side="left", fill="both", expand=True)
    scroll.pack(side="right", fill="y")
    return tree

def selected_index(tree):
    selection = tree.selection()
    if not selection:
        messagebox.showwarning("Select an item", "Please select an item first.")
        return None
    return int(selection[0])

def labeled_entry(parent, label, initial=""):
    ttk.Label(parent, text=label).pack(anchor="w", pady=(9, 3))
    entry = ttk.Entry(parent, width=48)
    entry.pack(anchor="w", ipady=5)
    if initial:
        entry.insert(0, initial)
    return entry

def labeled_combo(parent, label, values, initial=None):
    ttk.Label(parent, text=label).pack(anchor="w", pady=(9, 3))
    combo = ttk.Combobox(parent, values=values, state="readonly", width=45)
    combo.pack(anchor="w", ipady=4)
    if initial is not None:
        combo.set(initial)
    elif values:
        combo.current(0)
    return combo

def action_button(parent, text, command):
    ttk.Button(parent, text=text, command=command).pack(anchor="w", pady=(14, 0))


def show_dashboard():
    clear_content()
    page_heading("Dashboard", "Your study planner at a glance.")
    pending = sum(not a.completed_status for a in ass.assignment_list)
    completed = sum(a.completed_status for a in ass.assignment_list)
    cards = tk.Frame(content, bg="#f4f5f7")
    cards.pack(fill="x", pady=12)
    for title, value in (("Total assignments", len(ass.assignment_list)),
                         ("Pending", pending), ("Completed", completed),
                         ("Classes", len(cla.class_list))):
        card = tk.Frame(cards, bg="white", padx=22, pady=18,
                        highlightbackground="#e1e4e8", highlightthickness=1)
        card.pack(side="left", fill="x", expand=True, padx=(0, 12))
        tk.Label(card, text=str(value), bg="white", fg="#202938",
                 font=("Segoe UI", 24, "bold")).pack(anchor="w")
        tk.Label(card, text=title, bg="white", fg="#657080",
                 font=("Segoe UI", 10)).pack(anchor="w")
    ttk.Label(content, text="Upcoming / pending assignments",
              font=("Segoe UI", 14, "bold")).pack(anchor="w", pady=(25, 8))
    upcoming = [a for a in ass.assignment_list if not a.completed_status]
    upcoming.sort(key=lambda a: a.due_date)
    tree = make_tree(content, ("title", "course", "due", "priority"),
                     ("Assignment", "Course", "Due date", "Priority"),
                     (240, 170, 130, 100))
    for i, item in enumerate(upcoming):
        tree.insert("", "end", iid=str(i),
                    values=(item.title, item.course, item.due_date, item.priority))

def show_add_assignment():
    clear_content()
    page_heading("Add assignment", "Enter the assignment details below.")
    form = ttk.Frame(content)
    form.pack(anchor="nw")
    title = labeled_entry(form, "Assignment title")
    course = labeled_entry(form, "Course")
    due = labeled_entry(form, "Due date (e.g. 2026-12-30)")
    priority = labeled_combo(form, "Priority", ["LOW", "MEDIUM", "HIGH"])

    def save():
        values = [title.get().strip(), course.get().strip(), due.get().strip()]
        if not all(values):
            messagebox.showerror("Missing information", "Complete the title, course and due date.")
            return
        ass.add_assignment(Assignment(values[0], values[1], values[2], priority.get()))
        messagebox.showinfo("Saved", "Assignment added.")
        show_assignments()
    action_button(form, "Save assignment", save)

def show_assignments():
    clear_content()
    page_heading("Assignments", "Select an assignment to edit, complete or remove it.")
    tree = make_tree(content, ("title", "course", "due", "priority", "status"),
                     ("Assignment", "Course", "Due date", "Priority", "Status"),
                     (220, 150, 130, 100, 110))
    for i, item in enumerate(ass.assignment_list):
        tree.insert("", "end", iid=str(i),
                    values=(item.title, item.course, item.due_date,
                            item.priority, "Completed" if item.completed_status else "Pending"))
    buttons = ttk.Frame(content)
    buttons.pack(anchor="w", pady=14)

    def edit():
        index = selected_index(tree)
        if index is not None:
            show_edit_assignment(index)

    def toggle():
        index = selected_index(tree)
        if index is None:
            return
        item = ass.assignment_list[index]
        ass.update_assignment(item, "completed_status", not item.completed_status)
        show_assignments()

    def delete():
        index = selected_index(tree)
        if index is None:
            return
        if messagebox.askyesno("Confirm deletion", "Delete this assignment?"):
            ass.remove_assignment(index)
            show_assignments()

    ttk.Button(buttons, text="Edit selected", command=edit).pack(side="left", padx=(0, 8))
    ttk.Button(buttons, text="Mark complete / pending", command=toggle).pack(side="left", padx=8)
    ttk.Button(buttons, text="Delete selected", command=delete).pack(side="left", padx=8)

def show_edit_assignment(index):
    item = ass.assignment_list[index]
    clear_content()
    page_heading("Edit assignment", "Update the selected assignment.")
    form = ttk.Frame(content)
    form.pack(anchor="nw")
    title = labeled_entry(form, "Assignment title", item.title)
    course = labeled_entry(form, "Course", item.course)
    due = labeled_entry(form, "Due date", item.due_date)
    priority = labeled_combo(form, "Priority", ["LOW", "MEDIUM", "HIGH"], item.priority)
    status = tk.BooleanVar(value=item.completed_status)
    ttk.Checkbutton(form, text="Completed", variable=status).pack(anchor="w", pady=12)

    def save():
        if not all(x.get().strip() for x in (title, course, due)):
            messagebox.showerror("Missing information", "Fields cannot be empty.")
            return
        for field, value in (("title", title.get().strip()),
                             ("course", course.get().strip()),
                             ("due_date", due.get().strip()),
                             ("priority", priority.get()),
                             ("completed_status", status.get())):
            ass.update_assignment(item, field, value)
        show_assignments()
    action_button(form, "Save changes", save)
    ttk.Button(form, text="Cancel", command=show_assignments).pack(anchor="w", pady=8)

def show_add_class():
    clear_content()
    page_heading("Add class", "Add a course to your weekly timetable.")
    form = ttk.Frame(content)
    form.pack(anchor="nw")
    name = labeled_entry(form, "Course name")
    code = labeled_entry(form, "Course code")
    days = labeled_entry(form, "Days (comma-separated, e.g. MON,WED,FRI)")
    time = labeled_entry(form, "Time")
    location = labeled_entry(form, "Location")

    def save():
        values = [name.get().strip(), code.get().strip(), days.get().strip(),
                  time.get().strip(), location.get().strip()]
        if not all(values):
            messagebox.showerror("Missing information", "Complete all fields.")
            return
        valid_days = {"MON", "TUE", "WED", "THU", "FRI", "SAT", "SUN"}
        entered_days = [d.strip().upper() for d in values[2].split(",")]
        if any(d not in valid_days for d in entered_days):
            messagebox.showerror("Invalid days", "Use MON, TUE, WED, THU, FRI, SAT or SUN.")
            return
        cla.add_class(Class(*values))
        messagebox.showinfo("Saved", "Class added.")
        show_classes()
    action_button(form, "Save class", save)

def show_classes():
    clear_content()
    page_heading("Classes", "Select a class to edit or remove it.")
    tree = make_tree(content, ("name", "code", "days", "time", "location"),
                     ("Course", "Code", "Days", "Time", "Location"),
                     (180, 100, 150, 130, 150))
    for i, item in enumerate(cla.class_list):
        tree.insert("", "end", iid=str(i),
                    values=(item.course_name, item.course_code, item.days,
                            item.time, item.location))
    buttons = ttk.Frame(content)
    buttons.pack(anchor="w", pady=14)

    def edit():
        index = selected_index(tree)
        if index is not None:
            show_edit_class(index)

    def delete():
        index = selected_index(tree)
        if index is not None and messagebox.askyesno("Confirm deletion", "Delete this class?"):
            cla.remove_class(index)
            show_classes()

    ttk.Button(buttons, text="Edit selected", command=edit).pack(side="left", padx=(0, 8))
    ttk.Button(buttons, text="Delete selected", command=delete).pack(side="left", padx=8)

def show_edit_class(index):
    item = cla.class_list[index]
    clear_content()
    page_heading("Edit class", "Update the selected course.")
    form = ttk.Frame(content)
    form.pack(anchor="nw")
    name = labeled_entry(form, "Course name", item.course_name)
    code = labeled_entry(form, "Course code", item.course_code)
    days = labeled_entry(form, "Days (comma-separated)", item.days)
    time = labeled_entry(form, "Time", item.time)
    location = labeled_entry(form, "Location", item.location)

    def save():
        values = [name.get().strip(), code.get().strip(), days.get().strip(),
                  time.get().strip(), location.get().strip()]
        if not all(values):
            messagebox.showerror("Missing information", "Complete all fields.")
            return
        valid_days = {"MON", "TUE", "WED", "THU", "FRI", "SAT", "SUN"}
        if any(d.strip().upper() not in valid_days for d in values[2].split(",")):
            messagebox.showerror("Invalid days", "Use MON, TUE, WED, THU, FRI, SAT or SUN.")
            return
        for field, value in zip(("course_name", "course_code", "days", "time", "location"), values):
            cla.update_class(item, field, value)
        show_classes()
    action_button(form, "Save changes", save)
    ttk.Button(form, text="Cancel", command=show_classes).pack(anchor="w", pady=8)

def show_calendar():
    clear_content()
    page_heading("Weekly calendar", "Your classes arranged by day.")
    schedule = cal.build_schedule()
    columns = ttk.Frame(content)
    columns.pack(fill="both", expand=True)
    for day in Calendar.DAYS:
        panel = tk.Frame(columns, bg="white", padx=10, pady=12,
                         highlightbackground="#e1e4e8", highlightthickness=1)
        panel.pack(side="left", fill="both", expand=True, padx=3)
        tk.Label(panel, text=day, bg="white", fg="#202938",
                 font=("Segoe UI", 11, "bold")).pack(anchor="w", pady=(0, 10))
        if not schedule[day]:
            tk.Label(panel, text="No classes", bg="white", fg="#7b8491",
                     wraplength=110).pack(anchor="w")
        for item in schedule[day]:
            tk.Label(panel, text=f"{item.course_name}\n{item.time}\n{item.location}",
                     bg="#edf2f8", fg="#202938", justify="left",
                     wraplength=115, padx=7, pady=7).pack(fill="x", pady=4)

# -------------------- Navigation --------------------
tk.Label(sidebar, text="STUDY PLANNER", bg="#202938", fg="white",
         font=("Segoe UI", 15, "bold")).pack(anchor="w", padx=20, pady=(28, 30))

nav_items = [
    ("Dashboard", show_dashboard),
    ("Add assignment", show_add_assignment),
    ("View assignments", show_assignments),
    ("Add class", show_add_class),
    ("View classes", show_classes),
    ("Weekly calendar", show_calendar),
]
for label, command in nav_items:
    tk.Button(sidebar, text=label, command=command, anchor="w",
              bg="#202938", fg="white", activebackground="#34445c",
              activeforeground="white", relief="flat", bd=0,
              font=("Segoe UI", 10), padx=20, pady=12).pack(fill="x")

tk.Button(sidebar, text="Exit", command=root.destroy, anchor="w",
          bg="#202938", fg="#ffb4b4", activebackground="#34445c",
          activeforeground="white", relief="flat", bd=0,
          font=("Segoe UI", 10), padx=20, pady=12).pack(side="bottom", fill="x", pady=15)

show_dashboard()
root.mainloop()