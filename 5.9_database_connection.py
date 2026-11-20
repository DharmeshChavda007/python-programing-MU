#Write a program to connect Python with a database and execute SQL queries.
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

cur.execute("INSERT INTO students VALUES (1, 'Rahul', 85)")
cur.execute("INSERT INTO students VALUES (2, 'Amit', 90)")
cur.execute("INSERT INTO students VALUES (3, 'Priya', 95)")
con.commit()

cur.execute("SELECT * FROM students")

print("Student Records:")
rows = cur.fetchall()

for row in rows:
    print(row)

con.close()
