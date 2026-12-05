# Types of control structures: Sequential, Selection, Iteration
marks = float(input("Enter marks (0-100): "))

# Selection - if / elif / else
if marks < 0 or marks > 100:
    print("Invalid marks")
elif marks >= 90:
    grade = "O"
elif marks >= 80:
    grade = "A"
elif marks >= 70:
    grade = "B"
elif marks >= 60:
    grade = "C"
elif marks >= 50:
    grade = "D"
else:
    grade = "F"

if marks >= 0 and marks <= 100:
    # Nested if
    if grade in ("O", "A"):
        remark = "Excellent - Distinction"
    elif grade == "F":
        remark = "Reappear"
    else:
        remark = "Pass"
    # Sequential statements
    print("Grade :", grade)
    print("Remark:", remark)

# Iteration example: count pass marks from a list
scores = [45, 67, 89, 32, 55]
passed = 0
for s in scores:
    if s >= 50:
        passed += 1
print("Passed count in sample list:", passed)
