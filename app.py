import sqlite3
import pandas as pd
import streamlit as st

st.set_page_config(page_title="CS50 SQL Database Explorer", page_icon="🗄️", layout="wide")

@st.cache_resource
def init_db():
    conn = sqlite3.connect(":memory:", check_same_thread=False)
    with open("schema.sql", "r") as f:
        conn.executescript(f.read())

    # Seed sample academic data
    conn.executemany(
        "INSERT INTO students (full_name, email, department, cgpa, graduation_year) VALUES (?, ?, ?, ?, ?)",
        [
            ("Fizzah Afzal", "fizzah@example.edu", "Computer Science", 3.47, 2026),
            ("Ayesha Khan", "ayesha@example.edu", "Artificial Intelligence", 3.72, 2026),
            ("Usman Tariq", "usman@example.edu", "Cyber Security", 3.55, 2025),
            ("Bilal Ahmed", "bilal@example.edu", "Data Science", 3.38, 2026),
        ],
    )
    conn.executemany(
        "INSERT INTO faculty (name, specialization, department) VALUES (?, ?, ?)",
        [
            ("Prof. Ramzan Anwar", "Computer Vision & AI", "Computer Science"),
            ("Dr. Sana Malik", "Network & Endpoint Security", "Cyber Security"),
        ],
    )
    conn.executemany(
        "INSERT INTO publications (title, domain, pub_year, student_id, supervisor_id) VALUES (?, ?, ?, ?, ?)",
        [
            ("Real-Time Multi-Camera Surveillance with YOLOv11", "Computer Vision", 2026, 1, 1),
            ("Automated XDR Threat Triage in Enterprise Networks", "Cyber Security", 2026, 3, 2),
            ("Ethical Low-Cost AI Systems for Public Safety", "Trustworthy AI", 2026, 2, 1),
        ],
    )
    conn.executemany(
        "INSERT INTO scholarship_applications (student_id, program_name, country, status, submitted_date) VALUES (?, ?, ?, ?, ?)",
        [
            (1, "MSc Artificial Intelligence", "United Kingdom", "Submitted", "2026-12-03"),
            (1, "MSc Computer Science & AI", "Hungary", "Under Review", "2026-12-17"),
            (2, "MSc Machine Learning", "United Kingdom", "Shortlisted", "2026-11-28"),
            (3, "MSc Information Security", "Germany", "Awarded", "2026-10-15"),
        ],
    )
    conn.commit()
    return conn

conn = init_db()

st.title("🗄️ Relational Database & SQL Analytics Workbench (CS50 SQL)")
st.markdown("Normalized SQLite database showcasing foreign-key constraints, indexed views, and interactive SQL querying.")

tab1, tab2, tab3 = st.tabs(["📊 Academic Summary View", "🔍 Interactive SQL Console", "📐 Database Schema"])

with tab1:
    st.subheader("Pre-Compiled SQL View: `student_academic_summary`")
    summary_df = pd.read_sql_query("SELECT * FROM student_academic_summary ORDER BY cgpa DESC", conn)
    st.dataframe(summary_df, use_container_width=True)

    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Research Publications")
        pubs_df = pd.read_sql_query(
            """SELECT p.title, p.domain, s.full_name AS author, f.name AS supervisor
               FROM publications p
               JOIN students s ON p.student_id = s.student_id
               JOIN faculty f ON p.supervisor_id = f.faculty_id""",
            conn,
        )
        st.dataframe(pubs_df, use_container_width=True)
    with col2:
        st.subheader("Scholarship Applications")
        apps_df = pd.read_sql_query(
            """SELECT s.full_name, a.program_name, a.country, a.status
               FROM scholarship_applications a
               JOIN students s ON a.student_id = s.student_id""",
            conn,
        )
        st.dataframe(apps_df, use_container_width=True)

with tab2:
    st.subheader("Run Live Read-Only SQL Queries")
    default_query = "SELECT s.full_name, s.cgpa, a.program_name, a.country, a.status\nFROM students s\nJOIN scholarship_applications a ON s.student_id = a.student_id\nWHERE s.cgpa >= 3.45;"
    user_query = st.text_area("Write SQL SELECT Query:", value=default_query, height=130)
    if st.button("▶️ Execute Query"):
        if user_query.strip().upper().startswith("SELECT"):
            try:
                res = pd.read_sql_query(user_query, conn)
                st.dataframe(res, use_container_width=True)
            except Exception as e:
                st.error(f"SQL Syntax Error: {e}")
        else:
            st.warning("Only SELECT queries are permitted in the public demo console.")

with tab3:
    with open("schema.sql", "r") as f:
        st.code(f.read(), language="sql")
