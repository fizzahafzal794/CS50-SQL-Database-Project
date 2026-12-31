# CS50-SQL-Database-Project# 🗄️ University Research & Scholarship Management Relational Database (CS50 SQL Capstone)

A normalized relational database architecture and interactive SQL analytics web application built with **SQLite, SQL, Python, and Streamlit**—showcasing database design principles from **Harvard University's CS50 SQL: Introduction to Databases with SQL**.

## 🏗️ Database Architecture & Normalization (3NF)
- **Entities (`schema.sql`):** `Students`, `Faculty`, `Publications`, `Scholarships`, and `Applications` linked via strict `PRIMARY KEY` and `FOREIGN KEY` constraints.
- **Query Optimization:** Uses composite `INDEX` structures on foreign keys and status columns, plus pre-compiled SQL `VIEW`s for fast reporting.
- **Analytical Queries (`queries.sql`):** Demonstrates multi-table `INNER/LEFT JOIN`s, `CTE`s (Common Table Expressions), window rankings, and aggregate `GROUP BY` summaries.

## 🚀 How to Run Locally
1. Clone the repository:
   ```bash
   git clone https://github.com
   cd CS50-SQL-Database-Project
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Launch the interactive SQL portal:
   ```bash
   streamlit run app.py
   ```
