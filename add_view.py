import sqlite3
conn = sqlite3.connect("students.db")
name = input("Name: ")
branch = input("Branch: ")
marks = int(input("Marks: "))
conn.execute(
    "INSERT INTO students (name, branch, marks) VALUES (?, ?, ?)",
    (name, branch, marks))
conn.commit()
for row in conn.execute("SELECT * FROM students"):
   print(row)
conn.close()
