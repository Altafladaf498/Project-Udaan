CREATE TABLE courses (
    course_id SERIAL PRIMARY KEY,
    course_name VARCHAR(100) NOT NULL UNIQUE,
    duration INT NOT NULL CHECK (duration > 0)
);

CREATE TABLE students (
    student_id SERIAL PRIMARY KEY,
    first_name VARCHAR(50) NOT NULL,
    last_name VARCHAR(50) NOT NULL,
    email VARCHAR(100) NOT NULL UNIQUE,
    age INT NOT NULL CHECK (age > 0),
    course_id INT REFERENCES courses(course_id) NOT NULL,
    marks INT NOT NULL CHECK (marks BETWEEN 0 AND 100)
);  