import sqlite3
conn = sqlite3.connect("students.db")
conn.execute("""CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY, name TEXT NOT NULL,
    branch TEXT, marks INTEGER)""")
while True:
    print("\n1.Add 2.View 3.Update marks 4.Delete 5.Quit 6.search")
    choice = input("Choose: ")
    if choice == "1":
        name = input("Name: ")
        branch = input("Branch: ")
        marks = int(input("Marks: "))
        conn.execute(
            "INSERT INTO students (name, branch, marks) VALUES (?, ?, ?)",
            (name, branch, marks))
    elif choice == "2":
        for row in conn.execute("SELECT * FROM students"):
            print(row)
    elif choice == "3":
        sid = int(input("Student ID: "))
        marks = int(input("New marks: "))
        conn.execute("UPDATE students SET marks=? WHERE id=?", (marks, sid))
    elif choice == "4":
        sid = int(input("Student ID: "))
        conn.execute("DELETE FROM students WHERE id=?", (sid,))
    elif choice == "5":
        break
    elif choice == "6":
        name = input("Name to Search: ")
        for row in conn.execute("SELECT * FROM students WHERE name=?", (name,)):
            print(row)
    conn.commit()
conn.close()


