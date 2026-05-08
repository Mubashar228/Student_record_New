import streamlit as st
import pandas as pd
import sqlite3
from datetime import datetime
import plotly.express as px

# Database Connection
conn = sqlite3.connect('database.db', check_same_thread=False)
cursor = conn.cursor()

# Create Table
cursor.execute('''
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    student_name TEXT,
    class_name TEXT,
    father_name TEXT,
    admission_no TEXT,
    bform_no TEXT,
    cell_number TEXT,
    remarks TEXT,
    status TEXT,
    created_at TEXT
)
''')

conn.commit()

st.title("Student Management System")

menu = st.sidebar.selectbox(
    "Menu",
    ["Add Student", "View Students", "Monthly Analysis"]
)

# ADD STUDENT
if menu == "Add Student":

    st.header("Add Student Data")

    student_name = st.text_input("Student Name")
    class_name = st.text_input("Class")
    father_name = st.text_input("Father Name")
    admission_no = st.text_input("Admission No")
    bform_no = st.text_input("B-Form No")
    cell_number = st.text_input("Cell Number")
    remarks = st.text_area("Remarks")

    status = st.selectbox(
        "Regular Status",
        ["Regular", "Not Regular"]
    )

    if st.button("Save Student"):

        created_at = datetime.now().strftime("%Y-%m-%d")

        cursor.execute('''
        INSERT INTO students (
            student_name,
            class_name,
            father_name,
            admission_no,
            bform_no,
            cell_number,
            remarks,
            status,
            created_at
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            student_name,
            class_name,
            father_name,
            admission_no,
            bform_no,
            cell_number,
            remarks,
            status,
            created_at
        ))

        conn.commit()

        st.success("Student Saved Successfully!")

# VIEW STUDENTS
elif menu == "View Students":

    st.header("All Students")

    df = pd.read_sql_query(
        "SELECT * FROM students",
        conn
    )

    st.dataframe(df)

# MONTHLY ANALYSIS
elif menu == "Monthly Analysis":

    st.header("Monthly Analysis")

    df = pd.read_sql_query(
        "SELECT * FROM students",
        conn
    )

    if not df.empty:

        df['created_at'] = pd.to_datetime(df['created_at'])

        df['month'] = df['created_at'].dt.strftime('%Y-%m')

        monthly_counts = df.groupby('month').size().reset_index(name='students')

        fig = px.bar(
            monthly_counts,
            x='month',
            y='students',
            title='Monthly Student Entries'
        )

        st.plotly_chart(fig)

        status_counts = df['status'].value_counts().reset_index()

        status_counts.columns = ['Status', 'Count']

        pie_fig = px.pie(
            status_counts,
            names='Status',
            values='Count',
            title='Regular vs Not Regular'
        )

        st.plotly_chart(pie_fig)

    else:
        st.warning("No data available.")
