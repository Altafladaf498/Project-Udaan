import json
from pathlib import Path

base_dir = Path(__file__).resolve().parent
file_path = base_dir / "data" / "students.json"

valid_records = []
rejected_records = []

try:
    with file_path.open("r", encoding="utf-8") as file:
        data = json.load(file)

    students = data["students"]

    for student in students:
        student_id = student["student_id"]

        if "marks" not in student:
            reason = "Missing marks"

        elif student["marks"] is None:
            reason = "Null marks"

        elif type(student["marks"]) is not int:
            reason = "Invalid data type"

        elif not 0 <= student["marks"] <= 100:
            reason = "Marks out of range"

        else:
            valid_records.append({
                "student_id": student_id,
                "marks": student["marks"]
            })
            continue

        rejected_records.append({
            "student_id": student_id,
            "reason": reason
        })

    print("Valid Records:")
    for record in valid_records:
        print(record)

    print("\nRejected Records:")
    for record in rejected_records:
        print(record)

    print("\nFinal Summary")
    print("Total Records:", len(students))
    print("Valid Records:", len(valid_records))
    print("Rejected Records:", len(rejected_records))

except json.JSONDecodeError as e:
    print("Invalid JSON:", e.msg)
    print("Line:", e.lineno)

except FileNotFoundError:
    print("File not found")