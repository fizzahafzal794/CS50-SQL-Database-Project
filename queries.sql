-- 1. Top Performing Students with Publications & Active Scholarship Applications
SELECT * FROM student_academic_summary
WHERE cgpa >= 3.40
ORDER BY cgpa DESC, total_publications DESC;

-- 2. Faculty Supervision Workload & Research Output
SELECT
    f.name AS supervisor_name,
    f.specialization,
    COUNT(p.pub_id) AS supervised_papers
FROM faculty f
LEFT JOIN publications p ON f.faculty_id = p.supervisor_id
GROUP BY f.faculty_id
ORDER BY supervised_papers DESC;

-- 3. Scholarship Application Conversion Breakdown by Country
SELECT
    country,
    COUNT(*) AS total_apps,
    SUM(CASE WHEN status IN ('Shortlisted', 'Awarded') THEN 1 ELSE 0 END) AS successful_apps
FROM scholarship_applications
GROUP BY country;
