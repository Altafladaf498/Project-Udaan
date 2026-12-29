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

import csv
from pathlib import Path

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