# Day 05 - SQL Practice with PostgreSQL

## Overview

This project demonstrates how to create relational tables, 
apply constraints, insert records, and retrieve data using 
SQL queries in PostgreSQL.

## Objectives

1. To create a relational database using PostgreSQL.
2. To create tables and establish relationships between them.
3. To apply constraints to maintain data integrity.
4. To insert records into database tables.
5. To retrieve, filter, sort, and count records using SQL queries.

## Technologies Used

1. **PostgreSQL** – Database management system.
2. **SQL** – Language for defining and querying data.
3. **psql** – Command-line client for interacting with PostgreSQL.
4. **VS Code** – Code editor for writing and managing SQL files.
5. **Git** – Version control system for tracking changes.
6. **GitHub** – Platform for hosting and sharing repositories.

## Database Structure

### 1. Courses Table

This table stores course details, including the course ID,
course name, and duration. Each course is uniquely identified
by its primary key, `course_id`.

### 2. Students Table

This table stores student information, including student ID,
first name, last name, email, age, course ID, and marks.

The `course_id` column is a foreign key that references
the `course_id` column in the courses table, establishing
a relationship between the two tables.

## Concepts Covered

- Database and table creation
- SQL data types
- Primary Key and Foreign Key
- UNIQUE, NOT NULL, and CHECK constraints
- Referential integrity
- Table modification using ALTER TABLE
- Data insertion using INSERT INTO
- Data retrieval using SELECT
- Data filtering using WHERE
- Data sorting using ORDER BY (ASC and DESC)
- Limiting results using LIMIT
- Aggregate functions using COUNT()
- Removing duplicate values using DISTINCT
- Understanding NULL and empty strings
- Auto-incrementing IDs using SERIAL and sequences
- Constraint testing and error handling
- SQL file execution using psql

## File Structure
_______________________________________________________________________________________________
| File Name    | Description                                                                   |
|--------------|-------------------------------------------------------------------------------|
| schema.sql   | Creates tables and defines constraints.                                       |
| seed.sql     | Inserts sample records into the tables.                                       |
| practice.sql | Contains 14 SQL queries for data retrieval, filtering, sorting, and counting. |
| README.md    | Provides project documentation.                                               |
