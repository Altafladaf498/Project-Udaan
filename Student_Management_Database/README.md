# Student Management Database

A beginner-friendly relational database project built with **PostgreSQL** and **SQL** as part of Project Udaan.

## Project Overview

This project stores and manages student records. It demonstrates how to create a database and table, insert records, retrieve information, filter and sort data, calculate summary statistics, group records, and update or delete data.

## Tech Stack

- PostgreSQL
- SQL
- pgAdmin / PostgreSQL command-line tool (`psql`)

## Database Structure

**Database:** `udaan_database`

**Table:** `students`

| Column | Data type | Description |
|---|---|---|
| student_id | SERIAL PRIMARY KEY | Unique student ID |
| name | VARCHAR(100) | Student name |
| age | INT | Student age |
| course | VARCHAR(100) | Enrolled course |
| marks | INT | Marks out of 100 |

## Project Files

```text
Student_Management_Database/
├── create_database.sql
├── create_tables.sql
├── insert_data.sql
├── queries.sql
├── update_delete.sql
└── README.md
```

## Setup and Run

1. Install PostgreSQL and make sure its database service is running.
2. Open PowerShell or Command Prompt and connect:

   ```powershell
   psql -U postgres -h localhost -p 5432
   ```

3. Create the database (skip this if it already exists):

   ```sql
   CREATE DATABASE udaan_database;
   ```

4. Connect to it:

   ```sql
   \c udaan_database
   ```

5. Run the SQL files from the project directory:

   ```sql
   \i 'create_tables.sql'
   \i 'insert_data.sql'
   \i 'queries.sql'
   ```

   Run `update_delete.sql` separately when you want to practise modifying records. Its DELETE example is commented out to prevent accidental deletion.

   **Note:** `create_database.sql` is run while connected to the default `postgres` database, not while connected to `udaan_database`. If the database already exists, skip that step.

## SQL Concepts Practised

- `CREATE DATABASE` and `CREATE TABLE`
- `INSERT INTO`
- `SELECT` and selecting specific columns
- `WHERE`, `IN`, `BETWEEN`, `LIKE`
- `ORDER BY` and `LIMIT`
- `COUNT`, `AVG`, `SUM`, `MAX`, `MIN`
- `DISTINCT`
- `GROUP BY` and `HAVING`
- `UPDATE` and `DELETE`
- Primary keys and basic data constraints

## Example Queries

```sql
-- Find the highest-scoring students
SELECT * FROM students
ORDER BY marks DESC
LIMIT 3;

-- Calculate average marks
SELECT AVG(marks) AS average_marks
FROM students;

-- Count students in each course
SELECT course, COUNT(*) AS total_students
FROM students
GROUP BY course;
```

## Learning Outcome

Through this project, I practised designing a simple relational table, writing SQL queries, filtering and analysing records, and managing data using PostgreSQL.

---

**Project:** Student Management Database  
**Part of:** Project Udaan — Day 02
