#10.Write a program to retrieve database records using fetch one fetch many and fetch all methods.
import sqlite3
con = sqlite3.connect("student.db")
cur = con.cursor()
cur.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY,
    name TEXT,
    marks INTEGER
)
""")
cur.execute("SELECT COUNT(*) FROM students")

if cur.fetchone()[0] == 0:
    cur.executemany(
        "INSERT INTO students VALUES (?, ?, ?)",
        [
            (1, 'Rahul', 85),
            (2, 'Amit', 90),
            (3, 'Priya', 95),
            (4, 'Raj', 80),
            (5, 'Neha', 88)
        ]
    )

con.commit()

# 1. Using fetchone()
cur.execute("SELECT * FROM students")
print("Using fetchone():")
print(cur.fetchone())

# 2. Using fetchmany()
cur.execute("SELECT * FROM students")
print("\nUsing fetchmany():")
print(cur.fetchmany(3))

# 3. Using fetchall()
cur.execute("SELECT * FROM students")
print("\nUsing fetchall():")
print(cur.fetchall())

con.close()
