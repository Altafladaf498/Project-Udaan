import csv 
from pathlib import Path

base_dir = Path(__file__).resolve().parent

def read_csv(filename):
    file_path = base_dir / "data" / filename

    with file_path.open("r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)
        rows = list(reader)
        return reader.fieldnames, rows

header1, rows1 = read_csv("sample_py.csv")
header2, rows2 = read_csv("sample.csv")

print("Header matched:", header1 == header2)
print("Row count matched:",len(rows1) == len(rows2))
print("Data matched", rows1 == rows2)

def find_duplicates(rows):
    seen = set()
    duplicates = set()

    for row in rows:
        student_id = row["student_id"]

        if student_id in seen:
            duplicates.add(student_id)
        else:
            seen.add(student_id)

    return duplicates


print("Python duplicates:", find_duplicates(rows1))
print("SQL duplicates:", find_duplicates(rows2))