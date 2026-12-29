import csv 
from pathlib import Path 

base_dir = Path(__file__).resolve().parent
file_path = base_dir / 'data' / 'student_input.csv'

with file_path.open("r", encoding="utf-8", newline="") as file:
    reader = csv.DictReader(file)
    rows = list(reader)

#print("Total records:", len(rows))
#
#if rows:
#    print("First record:", rows[0])
#    print("Last record:", rows[-1])
#
#    if len(rows) >= 3:
#        print("Third student name:", repr(rows[2]['student_name']))
#        print("Third student marks:", repr(rows[2]['marks']))
#else:
#    print("No records found")


sample_path = base_dir / "sample_py.csv"

sample = rows[:3]

fields = ["student_id", "student_name", "course_name", "marks"]

with sample_path.open("w", encoding="utf-8", newline="") as file :
    writer = csv.DictWriter(file, fieldnames=fields)
    writer.writeheader()
    writer.writerows(sample)

print("Records exported:", len(sample))