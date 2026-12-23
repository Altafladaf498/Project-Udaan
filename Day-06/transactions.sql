-- Day 06: Transactions and savepoints
-- Run these examples on a practice copy of the Day 05 database.

-- 1. Full rollback
SELECT student_id, first_name, age, marks
FROM students
WHERE student_id = 1;

BEGIN;

UPDATE students
SET age = 19
WHERE student_id = 1
RETURNING age, marks;

ROLLBACK;

SELECT age, marks FROM students WHERE student_id = 1;

-- 2. Partial rollback
BEGIN;

UPDATE students SET age = 20 WHERE student_id = 1;
SAVEPOINT sp1;

UPDATE students SET marks = 100
WHERE student_id = 1
RETURNING age, marks;

ROLLBACK TO SAVEPOINT sp1;

SELECT age, marks FROM students WHERE student_id = 1;
-- Age is 20, marks are restored to the value before sp1.

ROLLBACK;

-- 3. Multiple savepoints
BEGIN;

UPDATE students SET age = 20 WHERE student_id = 1;
SAVEPOINT sp1;

UPDATE students SET marks = 100 WHERE student_id = 1;
SAVEPOINT sp2;

UPDATE students SET age = 25 WHERE student_id = 1;
SAVEPOINT sp3;

ROLLBACK TO SAVEPOINT sp2;

SELECT age, marks FROM students WHERE student_id = 1;
-- Age 20, marks 100. sp3 no longer exists.

ROLLBACK TO SAVEPOINT sp1;

SELECT age, marks FROM students WHERE student_id = 1;
-- Age 20, original marks.

ROLLBACK;

-- 4. Failed transaction recovery (run manually, line by line)
-- BEGIN;
-- UPDATE students SET age = 20 WHERE student_id = 1;
-- SAVEPOINT sp1;
-- UPDATE students SET marks = 101 WHERE student_id = 1; -- CHECK error
-- ROLLBACK TO SAVEPOINT sp1;
-- SELECT age, marks FROM students WHERE student_id = 1;
-- ROLLBACK;

-- 5. Isolation and COMMIT (two terminals, practice database only)
-- Session A: BEGIN;
-- Session A: UPDATE students SET age = 19 WHERE student_id = 1;
-- Session B: SELECT age FROM students WHERE student_id = 1;
-- Session A: COMMIT;
-- Session B: SELECT age FROM students WHERE student_id = 1;
-- Session B sees the committed change under READ COMMITTED.
