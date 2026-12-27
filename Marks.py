# Student Marks Calculator

marks = []

for i in range(1, 6):
    mark = float(input(f"Enter marks in subject {i}: "))

    if mark < 0 or mark > 100:
        print("Invalid marks! Enter marks between 0 and 100.")
        break

    marks.append(mark)

if len(marks) == 5:
    total = sum(marks)
    percentage = total / 5

    print("\n----- Student Result -----")
    print("Total Marks:", total)
    print("Percentage:", percentage, "%")

    if percentage >= 90:
        grade = "A"
    elif percentage >= 75:
        grade = "B"
    elif percentage >= 60:
        grade = "C"
    elif percentage >= 40:
        grade = "D"
    else:
        grade = "Fail"

    print("Grade:", grade)