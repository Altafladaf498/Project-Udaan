-- Connect to udaan_database before running this file.
CREATE TABLE IF NOT EXISTS students (
    student_id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    age INT CHECK (age > 0),
    course VARCHAR(100) NOT NULL,
    marks INT CHECK (marks BETWEEN 0 AND 100)
);
