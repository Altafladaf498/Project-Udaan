import csv
from pathlib import Path

<<<<<<< HEAD
file_path = Path(__file__).resolve().parent / "students.csv"

def read_students():
    if not file_path.exists():
        print("students.csv not found")
        return

    try:
        with file_path.open("r", encoding="utf-8", newline="") as file:
            reader = csv.DictReader(file)
            print("Columns:", reader.fieldnames)

            total = 0
            missing_marks = 0
            suspicious_marks = 0

            for row in reader:
                total += 1
                name = row.get("name")
                marks = row.get("marks")
                print(row)

                # Inspect raw values, without changing the CSV
                if marks is None or marks.strip() == "":
                    missing_marks += 1
                    print("Missing marks:", name)
                elif not marks.strip().isdigit():
                    suspicious_marks += 1
                    print("Suspicious marks:", name, repr(marks))

            print()
            print("Total records:", total)
            print("Missing marks:", missing_marks)
            print("Suspicious marks:", suspicious_marks)
    except FileNotFoundError:
        print("students.csv not found")

read_students()
=======
base_dir = Path(__file__).resolve().parent
file_path = base_dir / "students.csv"

with file_path.open("r", encoding="utf-8", newline="") as file:
    reader = csv.DictReader(file)
    students = list(reader)

print("Total records:", len(students))

if students:
    print("First student:", students[0])
else:
    print("No records found")

sample = [row.copy() for row in students[:5]]

for row in sample:
    if row["student_id"] == "3":
        row["marks"] = "40"

pass_count = 0
course_counts = {}
marks_list = []

for row in sample:

    marks = int(row["marks"])
    course = row["course_id"]

    marks_list.append(marks)

    if marks >= 40:
        pass_count += 1

    course_counts[course] = course_counts.get(course, 0) + 1

highest = max(marks_list, default=None)

print("Total Students:", len(sample))
print("Passed Students:", pass_count)
print("Highest Marks:", highest)
print("Course Counts:", course_counts)

>>>>>>> 4b7b4e7 (Day-11 Completed)
