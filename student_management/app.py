from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)
DATABASE = "students.db"

def get_db():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

def create_table():
    with get_db() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS students (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT NOT NULL,
                course TEXT NOT NULL
            )
        """)

@app.route("/")
def index():
    with get_db() as conn:
        students = conn.execute(
            "SELECT * FROM students ORDER BY id DESC"
        ).fetchall()
    return render_template("index.html", students=students)

@app.route("/add", methods=["GET", "POST"])
def add():
    if request.method == "POST":
        name = request.form["name"].strip()
        email = request.form["email"].strip()
        course = request.form["course"].strip()

        if not name or not email or not course:
            return "All fields are required.", 400

        with get_db() as conn:
            conn.execute(
                "INSERT INTO students (name, email, course) VALUES (?, ?, ?)",
                (name, email, course)
            )
        return redirect("/")
    return render_template("add.html")

@app.route("/edit/<int:student_id>", methods=["GET", "POST"])
def edit(student_id):
    with get_db() as conn:
        student = conn.execute(
            "SELECT * FROM students WHERE id = ?", (student_id,)
        ).fetchone()

        if student is None:
            return "Student not found.", 404

        if request.method == "POST":
            name = request.form["name"].strip()
            email = request.form["email"].strip()
            course = request.form["course"].strip()

            if not name or not email or not course:
                return "All fields are required.", 400

            conn.execute("""
                UPDATE students
                SET name = ?, email = ?, course = ?
                WHERE id = ?
            """, (name, email, course, student_id))
            return redirect("/")

    return render_template("edit.html", student=student)

@app.route("/delete/<int:student_id>", methods=["POST"])
def delete(student_id):
    with get_db() as conn:
        conn.execute("DELETE FROM students WHERE id = ?", (student_id,))
    return redirect("/")

if __name__ == "__main__":
    create_table()
    app.run(debug=True)
