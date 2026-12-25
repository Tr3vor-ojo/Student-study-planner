STUDENT STUDY PLANNER

Files:
- main.py: Tkinter graphical interface
- assignment.py / assignments.py: assignment model and JSON storage
- our_class.py / classes.py: class model and JSON storage
- study_calendar.py: weekly timetable builder

Run:
1. Keep all .py files in the same folder.
2. Open a terminal in that folder.
3. Run: python main.py

The program creates assignments.json and classes.json automatically in the
same folder the program is run from.

IMPORTANT:
The old calendar.py has been replaced with study_calendar.py. This avoids
conflicts with Python's built-in calendar module. Do not keep importing
Calendar from calendar.py in main.py.

Assignment due dates are stored as text. Enter them consistently, preferably
as YYYY-MM-DD, so the dashboard sorts them correctly.
