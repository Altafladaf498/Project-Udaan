-- Day 07: SQL JOIN practice
-- Use a fresh practice database with Day-05/schema.sql and seed.sql.
-- Assumes the original six students and four courses.

\pset null 'NULL'

SELECT s.student_id, s.first_name, s.marks, c.course_name, c.duration
FROM students AS s
INNER JOIN courses AS c ON s.course_id = c.course_id
ORDER BY s.student_id ASC;

-- Filtering joined records (revision)
SELECT s.student_id, s.first_name, s.marks, c.course_name, c.duration
FROM students AS s
INNER JOIN courses AS c ON s.course_id = c.course_id
WHERE s.marks >= 80
ORDER BY s.marks DESC;

BEGIN;
-- Temporary course without students; explicit ID avoids advancing the sequence.
INSERT INTO courses (course_id, course_name, duration)
VALUES (5, 'Cyber Security', 3);

SELECT c.course_name, s.first_name
FROM courses AS c
LEFT JOIN students AS s ON c.course_id = s.course_id
ORDER BY c.course_id, s.student_id;

SELECT s.first_name, c.course_name
FROM students AS s
RIGHT JOIN courses AS c ON s.course_id = c.course_id
ORDER BY c.course_id, s.student_id;

SELECT s.first_name, c.course_name
FROM students AS s
FULL OUTER JOIN courses AS c ON s.course_id = c.course_id
ORDER BY c.course_id, s.student_id;

SELECT s.first_name, c.course_name
FROM students AS s
CROSS JOIN courses AS c
ORDER BY s.student_id, c.course_id;

SELECT s1.first_name AS student_1, s2.first_name AS student_2, s1.course_id
FROM students AS s1
INNER JOIN students AS s2 ON s1.course_id = s2.course_id
AND s1.student_id < s2.student_id;

ROLLBACK;
SELECT COUNT(*) AS course_count FROM courses;
