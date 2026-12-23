-- Safe update practice
-- Preview the same rows that the UPDATE will affect.

SELECT student_id, first_name, marks
FROM students
WHERE marks BETWEEN 90 AND 97;

BEGIN;

UPDATE students
SET marks = marks + 3
WHERE marks BETWEEN 90 AND 97
RETURNING student_id, first_name, marks;

SELECT student_id, first_name, marks
FROM students
WHERE marks BETWEEN 90 AND 100
ORDER BY student_id;

ROLLBACK;

-- Verify that the original marks are restored.
SELECT student_id, first_name, marks
FROM students
WHERE marks BETWEEN 90 AND 100
ORDER BY student_id;

-- Follow-up exercise: release a savepoint without undoing changes.
BEGIN;

UPDATE students SET age = 20 WHERE student_id = 1;
SAVEPOINT sp1;
UPDATE students SET marks = 100 WHERE student_id = 1;
SAVEPOINT sp2;

RELEASE SAVEPOINT sp2;
SELECT age, marks FROM students WHERE student_id = 1;

ROLLBACK TO SAVEPOINT sp1;
SELECT age, marks FROM students WHERE student_id = 1;

ROLLBACK;
