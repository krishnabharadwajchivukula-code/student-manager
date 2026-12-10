import sqlite3
conn = sqlite3.connect("students.db")
conn.execute("""
CREATE TABLE IF NOT EXISTS students (
     id INTEGER PRIMARY KEY,
     name TEXT NOT NULL,
     branch TEXT,
     marks INTEGER
)
""")
conn.commit()
conn.close()
print("Database ready")
