import csv
from pathlib import Path

base_dir = Path(__file__).resolve().parent
file_path = base_dir / "students.csv"

with file_path.open("r", encoding="utf-8", newline="") as file:
    reader = csv.DictReader(file)
    rows = list(reader)

print("Total rows:", len(rows))

filtered_students = 0
for row in rows:
    if row["course_id"] == "101":
        print(row["student_name"], row["marks"])
        filtered_students += 1

print("Filtered students:", filtered_students)
