# 1. Functions and type conversion
def calculate_avg(marks):
    if not marks:
        return None

    total = 0
    for mark in marks:
        total += int(mark)
    return total / len(marks)


# 2. Clean and validate one mark
def validate_marks(mark):
    mark = mark.strip()

    if not mark:
        raise ValueError("Missing marks")

    mark = int(mark)

    if not 0 <= mark <= 100:
        raise ValueError("Marks out of range")

    return mark


# 3. Handle each record separately
def practice(marks):
    valid = []
    invalid = []

    for mark in marks:
        try:
            valid.append(validate_marks(mark))
        except ValueError as e:
            invalid.append(mark)
            print(repr(mark), "->", e)

    print("Valid:", valid, "Invalid:", invalid)
    print("Count matched:", len(marks) == len(valid) + len(invalid))

    avg = calculate_avg(valid)

    if avg is None:
        print("No valid marks available")
    else:
        print("Average:", round(avg, 2))


# 4. Edge cases
cases = [
    ["0", "100"],
    ["abc", "", "105", "-5", "   "],
    [],
    [" 85 ", " 95 "],
    ["0", "0", "0"],
    ["85", "8 5", "95"],
]

for case in cases:
    print("\nInput:", case)
    practice(case)