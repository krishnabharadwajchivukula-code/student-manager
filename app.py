import sqlite3
import pandas as pd
import streamlit as st

conn = sqlite3.connect("students.db")
conn.execute("""CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY, name TEXT NOT NULL,
    branch TEXT, marks INTEGER)""")

if conn.execute("SELECT COUNT(*) FROM students").fetchone()[0] == 0:
   conn.execute("""INSERT INTO students (name, branch, marks)
       VALUES('Demo Asha', 'CSE', 88), ('Demo Vikram', 'ECE', 76)""")
   conn.commit()

st.title("Student Record Manager")
st.warning("Public demo: use made-up names only. Records may reset.")

st.subheader("Add a student") 
with st.form("add", clear_on_submit = True):
     name = st.text_input("Name")
     branch = st.text_input("Branch")
     marks = st.number_input("Marks", 0, 100)
     if st.form_submit_button("Add Student") and name:
        conn.execute(
            "INSERT INTO students (name, branch, marks) VALUES (?, ?, ?)",
            (name, branch, marks))
        conn.commit()
        st.success("Student added")
      
st.subheader("Update or delete")
sid = st.number_input("Student ID to change", 1)
new_marks = st.number_input("New marks", 0, 100)
if st.button("Update marks"):
   conn.execute("UPDATE students SET marks = ? WHERE id = ?", (new_marks, sid))
   conn.commit()
if st.button("Delete student"):
   conn.execute("DELETE FROM students WHERE id = ?", (sid, ))
   conn.commit()

st.subheader("Records") 
search = st.text_input("Search by name")
df = pd.read_sql("SELECT * FROM students", conn)
st.dataframe(df[df["name"].str.contains(search, case = False, regex = False)],
   hide_index = True)
conn.close()




