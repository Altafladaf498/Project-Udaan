import csv
from pathlib import Path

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
