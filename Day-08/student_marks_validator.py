marks = ["85", " 90 ", "abc", "", "105", "-5", "100", "   ", "78", "0", "95", "8 5"]
#marks = ["0", "100", "-1", "101", ""]

def validate_marks(mark):
    mark = mark.strip()

    if mark == "":
        raise ValueError("Missing marks")

    mark = int(mark)

    if mark < 0 or mark > 100:
        raise ValueError("Marks out of range")
    return mark

valid_marks = []
invalid_marks = []

for mark in marks:
    try:
        result = validate_marks(mark)
        valid_marks.append(result)
    except ValueError as e:
        invalid_marks.append(mark)
        print(repr(mark),"->",e)

print()
print("Valid Marks:", valid_marks)
print("Invalid Marks:", invalid_marks)

print()

print("Total records:",len(marks))
print("Valid records:",len(valid_marks))
print("Invalid records:",len(invalid_marks))

print()

if len(marks) == len(valid_marks) + len(invalid_marks):
    print("Record count matched")
else:
    print("Record count mismatch")

print()

total_marks = sum(valid_marks)
print("Total marks:", total_marks)

if len(valid_marks) > 0:
    avg = total_marks / len(valid_marks)
    print("Average marks:", round(avg, 2))
else:
    print("No valid marks found")