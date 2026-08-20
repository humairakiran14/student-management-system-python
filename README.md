# Smart Student Record Management System

A menu-driven Python console application for managing student records — add, update,
delete, search, display, and sort students by GPA. Data is stored in a simple text
file, so no external database is needed to run it.

Built as part of the Python Development Internship at Aptura Tech Solutions (Batch 02, Week 1).

## Features

- **Add Student** — enter and save a new student record.
- **Update Student** — edit an existing student's details.
- **Delete Student** — remove a student record.
- **Search Student** — look up a student by their details.
- **Display All Students** — list every student currently stored.
- **Sort by GPA** — sort and display students by GPA (implemented with Bubble Sort, a reasonable choice given the small size of the dataset).

## Tech Stack

- Python 3
- Plain text file storage (`students.txt`) — no external database required

## How It Works

- All student records are stored as comma-separated lines in `students.txt`.
- On startup, the program loads existing records from `students.txt` (using
  `try`/`except FileNotFoundError` so a first run with no file yet doesn't crash).
- Every time a record is added, updated, or deleted, `save_students()` rewrites the
  entire file so it always reflects the current in-memory data.
- The whole program runs inside a single `while True` menu loop, with each menu
  option calling its own dedicated function.

## Project Structure

```
student-record-system/
├── student_management.py            # Menu loop and all feature functions
├── students.txt         # Generated automatically — stores student records
└── README.md
```

## Getting Started

```bash
python student_management.py
```

No installation is required beyond Python 3 itself — there are no external
dependencies.

## Notes

- `students.txt` is created automatically the first time you add a student; it
  isn't meant to be pre-populated in the repository.
- Sorting uses Bubble Sort, which is fine for a small, local dataset like this one.
  For a much larger dataset (e.g. 100,000+ records), a faster sort (O(n log n)) and
  a proper database with indexing would be a better fit — see the project's
  technical notes for that discussion.

## Author

Humaira — Python Development Intern, Aptura Tech Solutions (Batch 02)
