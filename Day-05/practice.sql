SELECT * 
FROM students ;

SELECT first_name, marks 
FROM students ;

SELECT * 
FROM students 
WHERE marks > 85 ;

SELECT * 
FROM students 
WHERE marks >= 85 ;

SELECT * 
FROM students
ORDER BY marks ASC ;

SELECT * 
FROM students 
ORDER BY marks DESC ;

SELECT first_name, marks 
FROM students 
WHERE marks > 80
ORDER BY marks DESC ;

SELECT first_name, marks 
FROM students
ORDER BY marks DESC
LIMIT 3 ;

SELECT COUNT(*) 
FROM students ;

SELECT COUNT(*)
FROM students
WHERE marks >= 85 ;

SELECT COUNT(*)
FROM students
WHERE age < 20 ;

SELECT COUNT(*)
FROM students
WHERE course_id = 1 ;

SELECT COUNT(DISTINCT age)
FROM students ;

SELECT first_name, age, marks
FROM students
WHERE age < 20 AND marks > 80
ORDER BY marks DESC
LIMIT 2;