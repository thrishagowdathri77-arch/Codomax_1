# Student Grade Analyzer
# CodeAlpha - Week 1 Project

print("=" * 40)
print("       STUDENT GRADE ANALYZER")
print("=" * 40)

# Get student details
name = input("Enter student name: ")

# Get subject marks
subject1 = float(input("Enter Subject 1 marks: "))
subject2 = float(input("Enter Subject 2 marks: "))
subject3 = float(input("Enter Subject 3 marks: "))

# Validate marks
if any(mark < 0 or mark > 100 for mark in [subject1, subject2, subject3]):
    print("Invalid marks! Enter marks between 0 and 100.")

else:
    # Calculate total and average
    total = subject1 + subject2 + subject3
    average = total / 3

    # Calculate grade and result
    if subject1 < 35 or subject2 < 35 or subject3 < 35:
        grade = "F"
        result = "FAIL"

    elif average >= 90:
        grade = "A+"
        result = "PASS"

    elif average >= 80:
        grade = "A"
        result = "PASS"

    elif average >= 70:
        grade = "B"
        result = "PASS"

    elif average >= 60:
        grade = "C"
        result = "PASS"

    elif average >= 50:
        grade = "D"
        result = "PASS"

    else:
        grade = "E"
        result = "PASS"

    # Display student report
    print("\n" + "=" * 40)
    print("          STUDENT REPORT")
    print("=" * 40)

    print("Student Name :", name)
    print("Subject 1    :", subject1)
    print("Subject 2    :", subject2)
    print("Subject 3    :", subject3)
    print("-" * 40)
    print("Total Marks  :", total, "/ 300")
    print("Average      :", round(average, 2), "%")
    print("Grade        :", grade)
    print("Result       :", result)

    print("=" * 40)
    print("       THANK YOU!")
    print("=" * 40)