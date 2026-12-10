import sqlite3
conn = sqlite3.connect("students.db")
action = input("update or delete? ")
sid = int(input("Student ID: "))
if action == "update":
   name = input("New name: ")
   branch = input("New branch: ")
   marks = int(input("New marks: "))
   conn.execute(
       "UPDATE students SET name=?, branch=?, marks=? WHERE id=?",
       (name, branch, marks, sid))
elif action == "delete":
     conn.execute("DELETE FROM students WHERE id=?", (sid,))
conn.commit()
for row in conn.execute("SELECT * FROM students"):
    print(row)
conn.close()
