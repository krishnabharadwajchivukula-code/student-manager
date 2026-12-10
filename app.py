import sqlite3
import pandas as pd
import streamlit as st 
conn = sqlite3.connect("students.db")
conn.execute("""CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY, name TEXT NOT NULL,
    branch TEXT, marks INTEGER)""")
st.title("Student Record Manager")
st.warning("Public demo: use made-up name only. Records may reset.")
with st.form("add", clear_on_submit=True):
    name = st.text_input("Name")
    branch = st.text_input("Branch")
    marks = st.number_input("Marks", 0, 100)
    if st.form_submit_button("Add student") and name.strip():
        conn.execute(
            "INSERT INTO students (name, branch, marks) VALUES (?, ?, ?)",
            (name, branch, marks),
        )
        conn.commit()
sid = st.number_input("Student ID to change", 1)
new_marks = st.number_input("New marks", 0, 100)
if st.button("Update marks"):
    conn.execute("UPDATE students SET marks=? WHERE id=?", (new_marks, sid))
    conn.commit()
if st.button("Delete student"):
        conn.execute("DELETE FROM students WHERE id=?", (sid,))
        conn.commit()
search = st.text_input("Search by name")
df = pd.read_sql("SELECT * FROM students", conn)
st.dataframe(df[df["name"].str.contains(search, case=False, regex=False)],
            hide_index=True)
conn.close()






