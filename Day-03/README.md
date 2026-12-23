# Day 03 - Foreign Keys and SQL Practice

## Topics

- Primary key and foreign key
- Referential integrity
- Updating records using a course ID
- NULL values in a foreign key
- INSERT, UPDATE, DELETE and SELECT
- SERIAL and sequences

## Practical work

I continued working with the students and courses tables from Day 02. I checked that a valid course ID can be assigned to a student, while an invalid course ID is rejected. A foreign key allows NULL when the column is not defined as NOT NULL.

## SQL practice

These queries were used with the original Day 03 database. Run them only on a practice database with the same table structure.

```sql
SELECT * FROM students;
SELECT * FROM courses;

UPDATE students
SET course_id = (
    SELECT course_id FROM courses
    WHERE course_name = 'Computer Science'
)
WHERE student_id = 1;

SELECT * FROM students WHERE student_id = 1;

-- Remove the test record created during practice.
DELETE FROM students WHERE student_id = 4;
SELECT * FROM students;
```

## What I observed

After deleting the test student with ID 4, the table contained student IDs 1 and 2. PostgreSQL did not renumber the remaining records. A sequence can have gaps because deleted IDs are not automatically reused.

I also learned to use the psql commands \d and \dt to inspect relations and tables.

Day 05 contains the later version of the database schema and sample data.
