-- Normalized Relational Database Schema (3NF)
CREATE TABLE IF NOT EXISTS students (
    student_id INTEGER PRIMARY KEY AUTOINCREMENT,
    full_name TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL,
    department TEXT NOT NULL,
    cgpa REAL CHECK (cgpa >= 0.0 AND cgpa <= 4.0),
    graduation_year INTEGER NOT NULL
);

CREATE TABLE IF NOT EXISTS faculty (
    faculty_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    specialization TEXT NOT NULL,
    department TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS publications (
    pub_id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    domain TEXT NOT NULL,
    pub_year INTEGER NOT NULL,
    student_id INTEGER NOT NULL,
    supervisor_id INTEGER NOT NULL,
    FOREIGN KEY (student_id) REFERENCES students(student_id) ON DELETE CASCADE,
    FOREIGN KEY (supervisor_id) REFERENCES faculty(faculty_id) ON DELETE RESTRICT
);

CREATE TABLE IF NOT EXISTS scholarship_applications (
    app_id INTEGER PRIMARY KEY AUTOINCREMENT,
    student_id INTEGER NOT NULL,
    program_name TEXT NOT NULL,
    country TEXT NOT NULL,
    status TEXT CHECK (status IN ('Submitted', 'Under Review', 'Shortlisted', 'Awarded')),
    submitted_date TEXT NOT NULL,
    FOREIGN KEY (student_id) REFERENCES students(student_id) ON DELETE CASCADE
);

-- Performance Indexes
CREATE INDEX IF NOT EXISTS idx_student_dept ON students(department);
CREATE INDEX IF NOT EXISTS idx_app_status ON scholarship_applications(status);

-- Executive Reporting View
CREATE VIEW IF NOT EXISTS student_academic_summary AS
SELECT
    s.student_id,
    s.full_name,
    s.department,
    s.cgpa,
    COUNT(DISTINCT p.pub_id) AS total_publications,
    COUNT(DISTINCT a.app_id) AS total_applications
FROM students s
LEFT JOIN publications p ON s.student_id = p.student_id
LEFT JOIN scholarship_applications a ON s.student_id = a.student_id
GROUP BY s.student_id;
