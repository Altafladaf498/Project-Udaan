-- View all students
SELECT * FROM students ORDER BY student_id;

-- Select specific columns
SELECT name, course, marks FROM students;

-- Filter records
SELECT * FROM students WHERE marks > 85;
SELECT * FROM students WHERE course = 'Computer Science';

-- Sorting and limiting
SELECT * FROM students ORDER BY marks DESC;
SELECT * FROM students ORDER BY marks DESC LIMIT 3;

-- Aggregate functions
SELECT COUNT(*) AS total_students FROM students;
SELECT AVG(marks) AS average_marks FROM students;
SELECT SUM(marks) AS total_marks FROM students;
SELECT MAX(marks) AS highest_marks FROM students;
SELECT MIN(marks) AS lowest_marks FROM students;

-- Distinct values and conditions
SELECT DISTINCT course FROM students;
SELECT * FROM students WHERE marks BETWEEN 80 AND 95;
SELECT * FROM students WHERE course IN ('Computer Science', 'Information Technology');
SELECT * FROM students WHERE name LIKE 'A%';

-- Grouping and filtering groups
SELECT course, COUNT(*) AS student_count, ROUND(AVG(marks), 2) AS average_marks
FROM students
GROUP BY course;

SELECT course, AVG(marks) AS average_marks
FROM students
GROUP BY course
HAVING AVG(marks) >= 80;
