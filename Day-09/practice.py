<<<<<<< HEAD
# Day 09 - Combined practice examples from the lesson
=======
#file = open(r"Day-09\students.csv", "r", encoding="utf-8", newline="")

#print(file.name)
#print(file.mode)
#print(file.closed)

#data = file.read()
#print(data)
#print(type(data))
#print(file.read())
#print(file.read())

#file.seek(0)
#print(file.read())

#print(file.readline(), end="")
#print(file.readline(), end="")
#print(file.readline(), end="")

#data = file.readlines()
#print(data)
#print(type(data))
#print(len(data))
#print(data[0])
#print(data[1])

#file = open(r"Day-09\demo.txt", "w", encoding="utf-8", newline="")

#result = file.write("Hello World")
#print(result)

#file = open(r"Day-09\demo.txt", "a", encoding="utf-8", newline="")

#result = file.write("\nDay 09")
#print(result)

#file.close()
#print(file.closed)

#with open(r"Day-09\demo.txt", "a", encoding="utf-8", newline="") as file:
#    data = file.read()
#    print(file.closed)

#print(file.closed)
#print(data)

#from pathlib import Path
#
#base_dir = Path(__file__).resolve().parent
#file_path = base_dir / "students.csv"
#
#print(base_dir)
#print(file_path)
#print(file_path.exists())
#print(file_path.name)
#print(file_path.suffix)
#
#with file_path.open("r", encoding="utf-8", newline="") as file :
#    print(file.read())

#import csv
#from pathlib import Path
#
#base_dir = Path(__file__).resolve().parent
#file_path = base_dir / "students.csv"
#
#with file_path.open("r", encoding="utf-8", newline="") as file :
#    
#    reader = csv.reader(file)
#
#    header = next(reader)
#    print("header:",header)
#
#    count = 0
#
#    for row in reader:
#        print(row)
#        count += 1
#
#    print("Total records:", count)

#import csv
#from pathlib import Path
#
#base_dir = Path(__file__).resolve().parent
#file_path = base_dir / "students.csv"
#
#with file_path.open("r", encoding="utf-8", newline="") as file :
#    
#    reader = csv.DictReader(file)
#
#    print(reader.fieldnames)
#
#    for row in reader:
#        print(row["name"],row["marks"])
>>>>>>> 4b7b4e7 (Day-11 Completed)

import csv
from pathlib import Path

<<<<<<< HEAD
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
=======
base_dir = Path(__file__).resolve().parent
file_path = base_dir / "students.csv"

with file_path.open("r", encoding="utf-8", newline="") as file:
    reader = csv.DictReader(file)
    rows = list(reader)

ids = set()

for row in rows:
    sid = row["student_id"]
    ids.add(sid)

    if sid in ("6", "7", "8", "9"):
        print(sid, repr(row["name"]), repr(row["marks"]))

print("Total records =", len(rows))
print("Unique IDs =", len(ids))
>>>>>>> 4b7b4e7 (Day-11 Completed)
