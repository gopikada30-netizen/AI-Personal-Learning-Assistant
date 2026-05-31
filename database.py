import sqlite3

def create_database():
    conn = sqlite3.connect("student_data.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS scores(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        student_name TEXT,
        subject TEXT,
        score INTEGER
    )
    """)

    conn.commit()
    conn.close()


def save_score(student_name, subject, score):
    conn = sqlite3.connect("student_data.db")
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO scores(student_name, subject, score) VALUES (?, ?, ?)",
        (student_name, subject, score)
    )

    conn.commit()
    conn.close()


def get_scores():
    conn = sqlite3.connect("student_data.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM scores")

    data = cursor.fetchall()

    conn.close()

    return data