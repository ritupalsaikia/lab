
from flask import Flask, request
import psycopg2
import os

app = Flask(__name__)

def get_db_connection():
    return psycopg2.connect(
        host=os.getenv("DB_HOST", "db"),
        database=os.getenv("DB_NAME", "studentdb"),
        user=os.getenv("DB_USER", "admin"),
        password=os.getenv("DB_PASSWORD", "admin123")
    )

def initialize_database():
    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id SERIAL PRIMARY KEY,
            name VARCHAR(100),
            roll_number VARCHAR(20)
        )
    """)

    conn.commit()
    cur.close()
    conn.close()


@app.route("/")
def home():
    return """
    <h1>Student Management System</h1>

    <h3>Add Student</h3>

    <form action="/add" method="POST">
        Name: <input name="name" required><br><br>
        Roll Number: <input name="roll_number" required><br><br>
        <button type="submit">Add Student</button>
    </form>

    <br>
    <a href="/students">View Students</a>
    """


@app.route("/add", methods=["POST"])
def add_student():
    name = request.form["name"]
    roll_number = request.form["roll_number"]

    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute(
        "INSERT INTO students (name, roll_number) VALUES (%s, %s)",
        (name, roll_number)
    )

    conn.commit()
    cur.close()
    conn.close()

    return "Student added successfully! <a href='/'>Go Back</a>"


@app.route("/students")
def get_students():
    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute("SELECT * FROM students ORDER BY id")
    students = cur.fetchall()

    cur.close()
    conn.close()

    output = "<h1>Student Records</h1>"

    for student in students:
        output += f"<p>{student[0]} - {student[1]} - {student[2]}</p>"

    output += "<a href='/'>Go Back</a>"

    return output


if __name__ == "__main__":
    initialize_database()
    print("Database connected successfully!")
    app.run(host="0.0.0.0", port=5000)
