#import json
#from pathlib import Path
#
#base_dir = Path(__file__).resolve().parent
#file_path = base_dir / "data" / "students.json"
#
#with file_path.open("r", encoding="utf-8") as file:
#    data = json.load(file)
#
#students = data["students"]
#
## 1. First student name
#print(students[0]["name"])
#
## 2. Third student marks
#print(students[2]["marks"])
#
## 3. Last student dictionary
#print(students[-1])
#
## 4. All student names
#for student in students:
#    print(student["name"])
#
#    extracted_data = []
#
#for student in students:
#    record = {
#        "student_id": student["student_id"],
#        "marks": student.get("marks")
#    }
#
#    extracted_data.append(record)
#
#print(extracted_data)


#import json
#
#text = '{"name": "Altaf", "marks": 85,}'
#
#try:
#    data = json.loads(text)
#    print(data)
#
#except json.JSONDecodeError:
#    print("Invalid JSON format")
#
#print("Program continues")

import json

text = '{"name": "Altaf", "marks": 85,}'

try:
    data = json.loads(text)

except json.JSONDecodeError as e:
    print("Error:", e.msg)
    print("Line:", e.lineno)
    print("Column:", e.colno)