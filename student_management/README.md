# Student Management System

A beginner-friendly web application built with Python, Flask, HTML, CSS, and SQLite.

## Features
- Add student records
- View all students
- Edit student records
- Delete student records
- Store data in a local SQLite database

## Requirements
- Python 3.9 or newer
- pip

## Run the project

1. Extract the ZIP file.
2. Open a terminal in the `student_management` folder.
3. (Optional but recommended) Create and activate a virtual environment:

   Windows:
   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```

   macOS/Linux:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

4. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

5. Start the app:

   ```bash
   python app.py
   ```

6. Open http://127.0.0.1:5000 in your browser.

The `students.db` database is created automatically the first time the app starts.

## Project structure

```text
student_management/
├── app.py
├── requirements.txt
├── README.md
├── templates/
│   ├── index.html
│   ├── add.html
│   └── edit.html
└── static/
    └── style.css
```

Note: This is a learning/demo project. Before deploying publicly, add authentication, CSRF protection, stronger validation, and production server configuration.
