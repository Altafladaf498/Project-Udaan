# Day 09 - Combined practice examples from the lesson

import csv
from pathlib import Path

# 1. File path
base_dir = Path(__file__).resolve().parent
file_path = base_dir / "students.csv"

print("Current folder:", Path.cwd())
print("Script folder:", base_dir)
print("File path:", file_path)
print("File exists:", file_path.exists())
print("File name:", file_path.name)
print("Extension:", file_path.suffix)

# 2. File reading and file pointer
with file_path.open("r", encoding="utf-8", newline="") as file:
    data = file.read()
    print(data)
    print(repr(file.read()))

    file.seek(0)
    print(file.readline().strip())
    file.seek(0)
    lines = file.readlines()
    print("Total lines:", len(lines))
    print("File closed:", file.closed)

print("File closed:", file.closed)

# Write and append practice (uncomment to run separately)
# with (base_dir / "demo.txt").open("w", encoding="utf-8") as file:
#     print(file.write("Hello World"))
# with (base_dir / "demo.txt").open("a", encoding="utf-8") as file:
#     print(file.write("\nDay 09"))

# 3. csv.reader - list based access
with file_path.open("r", encoding="utf-8", newline="") as file:
    reader = csv.reader(file)
    header = next(reader)
    first = next(reader)
    students = list(reader)

    print("Columns:", header)
    print("First record:", first)
    print("First name:", first[1])
    print("Remaining records:", len(students))
    print("Exhausted reader:", list(reader))
    print("Next row:", next(reader, None))

# 4. csv.DictReader - column name based access
with file_path.open("r", encoding="utf-8", newline="") as file:
    reader = csv.DictReader(file)
    print("Columns:", reader.fieldnames)

    for row in reader:
        print(row["name"], row["marks"])

# 5. List of dictionaries
with file_path.open("r", encoding="utf-8", newline="") as file:
    reader = csv.DictReader(file)
    students = list(reader)
    print("First student:", students[0]["name"])
    print("Marks type:", type(students[0]["marks"]))
    print("Age:", students[0].get("age", "Missing"))
