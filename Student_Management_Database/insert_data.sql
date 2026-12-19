-- Sample records. NOT EXISTS prevents duplicate sample rows on reruns.
INSERT INTO students (name, age, course, marks)
SELECT 'Altaaf', 18, 'Computer Science', 85
WHERE NOT EXISTS (
    SELECT 1 FROM students
    WHERE name = 'Altaaf' AND course = 'Computer Science'
);

INSERT INTO students (name, age, course, marks)
SELECT 'Alex', 19, 'Computer Science', 89
WHERE NOT EXISTS (
    SELECT 1 FROM students
    WHERE name = 'Alex' AND course = 'Computer Science'
);

INSERT INTO students (name, age, course, marks)
SELECT 'Sara', 18, 'Information Technology', 92
WHERE NOT EXISTS (
    SELECT 1 FROM students
    WHERE name = 'Sara' AND course = 'Information Technology'
);

INSERT INTO students (name, age, course, marks)
SELECT 'Rahul', 20, 'Computer Science', 76
WHERE NOT EXISTS (
    SELECT 1 FROM students
    WHERE name = 'Rahul' AND course = 'Computer Science'
);

INSERT INTO students (name, age, course, marks)
SELECT 'Ayesha', 19, 'Information Technology', 88
WHERE NOT EXISTS (
    SELECT 1 FROM students
    WHERE name = 'Ayesha' AND course = 'Information Technology'
);
