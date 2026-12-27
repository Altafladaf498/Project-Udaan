# Day 10 - Revision Notes

Quick revision of Days 01–09. No new project today.

## Day 01 - Python Basics
- Variables, lists, loops, conditions and functions.
- Calculate total, average, highest and lowest marks.
- Validate marks between 0 and 100.

## Day 02 - PostgreSQL Basics
- Create databases and tables; use INSERT, SELECT, UPDATE and DELETE.
- WHERE filters rows, ORDER BY sorts them and LIMIT restricts results.
- COUNT, SUM, AVG, MIN, MAX, GROUP BY and HAVING.

## Day 03 - Database Relationships
- Primary key identifies a record; foreign key references another table.
- A foreign key can be NULL unless it is also NOT NULL.
- SERIAL uses a sequence; deleted IDs are not automatically reused.

## Day 04 - SQL Files and Revision
- PostgreSQL is an ORDBMS; SQL files contain commands, not live database records.
- DDL: CREATE, ALTER, DROP; DML: INSERT, UPDATE, DELETE; DQL: SELECT.
- psql: `\c` connects, `\dt` lists tables, `\d` describes a table, `\i` runs a file.

## Day 05 - Constraints and Queries
- PRIMARY KEY, FOREIGN KEY, UNIQUE, NOT NULL and CHECK protect data integrity.
- ALTER TABLE changes the schema.
- COUNT(*) counts rows; COUNT(column) counts non-NULL values.
- NULL is missing/unknown; an empty string is a value. Use IS NULL.

## Day 06 - Transactions
- BEGIN starts a transaction; COMMIT saves; ROLLBACK undoes uncommitted changes.
- SAVEPOINT allows partial rollback; rolling back to an earlier one removes later savepoints.
- RETURNING shows changed rows. Check the WHERE condition before UPDATE or DELETE.
- For marks + 3, include marks from 90 to 97 if the maximum is 100.

## Day 07 - JOINs
- INNER: matched rows; LEFT: all left rows; RIGHT: all right rows; FULL: all rows from both sides.
- CROSS: every combination; SELF: a table joined to itself using aliases.
- Correct relationship: students.course_id = courses.course_id.
- Example: Sara's student_id = 6, course_id = 2. Joining student_id to course_id showed Cyber Security instead of Data Science. Both SELECTs returned 4 rows; neither changed any data. Row count alone does not prove a JOIN is correct.

## Day 08 - Python Data Validation
- strip() removes surrounding spaces; int() converts integer text.
- try/except handles errors; raise ValueError rejects invalid marks.
- Total records = valid + invalid records.
- Check that valid marks exist before calculating an average.

## Day 09 - CSV Handling
- CSV stores rows and columns; use the Python csv module.
- Open files with with open(..., newline="", encoding="utf-8").
- csv.reader() returns lists; csv.DictReader() returns dictionaries using headers.
- CSV values are strings; convert numeric fields before calculations.
- next(reader) consumes one row; list(reader) consumes remaining rows.
- Missing fields may be None; empty fields are ''; extra fields can use restkey.
- row.get(key, default) uses the default only if the key is absent.
- Inspect columns, count records and identify missing or suspicious marks. Pending: run the final practical independently.

## Self-check
- Explain primary key vs foreign key and WHERE vs HAVING.
- Write an INNER JOIN using course IDs. Verify the actual course name.
- Update marks in a transaction and roll it back.
- Validate 85, abc, 105, 0 and an empty string; test an empty valid list.
- Read a CSV with DictReader; distinguish missing, empty and zero marks.
- Check git status before committing; use git add, commit, push and pull.
