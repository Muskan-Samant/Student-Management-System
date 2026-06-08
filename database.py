import sqlite3

DB_NAME = "students.db"

def connect():
    return sqlite3.connect(DB_NAME)


def init_db():
    conn = connect()
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS students (
        roll INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        marks TEXT NOT NULL
    )
    """)

    conn.commit()
    conn.close()


def insert_student(name, roll, marks):
    conn = connect()
    cur = conn.cursor()

    cur.execute(
        "INSERT INTO students (roll, name, marks) VALUES (?, ?, ?)",
        (roll, name, ",".join(map(str, marks)))
    )

    conn.commit()
    conn.close()


def get_all_students():
    conn = connect()
    cur = conn.cursor()

    cur.execute("SELECT * FROM students")
    rows = cur.fetchall()

    conn.close()
    return rows


def update_student(roll, name, marks):
    conn = connect()
    cur = conn.cursor()

    cur.execute("""
        UPDATE students
        SET name = ?, marks = ?
        WHERE roll = ?
    """, (name, ",".join(map(str, marks)), roll))

    conn.commit()
    conn.close()


def delete_student(roll):
    conn = connect()
    cur = conn.cursor()

    cur.execute("DELETE FROM students WHERE roll = ?", (roll,))

    conn.commit()
    conn.close()


def get_student(roll):
    conn = connect()
    cur = conn.cursor()

    cur.execute("SELECT * FROM students WHERE roll = ?", (roll,))
    row = cur.fetchone()

    conn.close()
    return row
