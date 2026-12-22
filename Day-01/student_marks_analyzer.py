
def calculate_percentage(marks):
    return sum(marks) / len(marks)


def find_highest(marks):
    highest = marks[0]
    for mark in marks:
        if mark > highest:
            highest = mark
    return highest


def find_lowest(marks):
    lowest = marks[0]
    for mark in marks:
        if mark < lowest:
            lowest = mark
    return lowest


def check_result(marks):
    for mark in marks:
        if mark < 40:
            return "FAIL"
    return "PASS"


# Taking marks input
marks = []

for i in range(5):
    while True:
        try:
            mark = int(input(f"Enter marks for subject {i+1}: "))

            if 0 <= mark <= 100:
                marks.append(mark)
                break
            else:
                print("Enter marks between 0 and 100.")

        except ValueError:
            print("Please enter a valid number.")


# Calculations
total_marks = sum(marks)
subjects = len(marks)
percentage = calculate_percentage(marks)

# Display results
print("\n===== STUDENT REPORT =====")
print("Marks          :", marks)
print("Total Subjects :", subjects)
print("Total Marks    :", total_marks)
print(f"Percentage     : {percentage:.2f}%")
print("Highest Marks  :", find_highest(marks))
print("Lowest Marks   :", find_lowest(marks))
print("Final Result   :", check_result(marks))
