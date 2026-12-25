# Day 07 - SQL JOIN Practice

Practiced joining the students and courses tables in PostgreSQL using the existing Day 05 database.

## Topics

- INNER, LEFT, RIGHT and FULL OUTER JOIN
- CROSS JOIN and SELF JOIN
- Table aliases and matching conditions
- NULL display in psql
- Using a temporary course to see unmatched rows

## Results

The INNER JOIN returned six matching students. With a temporary fifth course and no enrolled students, LEFT, RIGHT and FULL JOIN should each return seven rows. CROSS JOIN gives 30 combinations. SELF JOIN finds two same-course student pairs without matching a student to themselves or repeating reversed pairs.

## Files

- `joins.sql` - Practice queries, including a transaction and rollback for the temporary course.

## Running the file

Use a fresh practice database, execute [Day 05 schema](../Day-05/schema.sql) and [seed data](../Day-05/seed.sql), then run `joins.sql` using psql. The sample marks may differ from the live practice database after earlier updates. The saved SQL file has not yet been independently rerun.

JOIN exercises completed. Final independent SQL checkpoint and score still pending.
