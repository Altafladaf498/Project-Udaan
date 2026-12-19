-- UPDATE example: change Alex's marks.
-- Run this statement when you intentionally want to change the record.
UPDATE students
SET marks = 93
WHERE name = 'Alex' AND course = 'Computer Science';

-- Verify the update.
SELECT * FROM students
WHERE name = 'Alex' AND course = 'Computer Science';

-- DELETE example (kept commented to prevent accidental data loss).
-- Uncomment only when you intentionally want to delete this specific record:
-- DELETE FROM students
-- WHERE name = 'Rahul' AND course = 'Computer Science';
