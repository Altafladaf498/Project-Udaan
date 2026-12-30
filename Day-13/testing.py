import json

def test_student(text):
    try:
        student = json.loads(text)

        if "marks" not in student:
            print("Rejected: Missing marks")

        elif student["marks"] is None:
            print("Rejected: Null marks")

        else:
            print("Accepted:", student["marks"])

    except json.JSONDecodeError as e:
        print("Invalid JSON:", e.msg)
        print("Line:", e.lineno)


# Test Case 1
test_student('{"student_id": 1, "marks": 85}')

# Test Case 2
test_student('{"student_id": 2}')

# Test Case 3
test_student('{"student_id": 3, "marks": 95,}')

# Test Case 4
test_student('{"student_id": 4, "marks": null}')

# Test Case 5
test_student('{"student_id": 5, "marks": 0}')