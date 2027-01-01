print("================================")
print("   STUDENT GRADE & CGPA TRACKER")
print("================================")

student_name = input("Enter your name: ")
student_id = input("Enter your student ID: ")

print("\nWelcome,", student_name)
print("Student ID:", student_id)

print("\nLet's calculate your GPA!")

course_count = int(input("How many courses are you taking? "))

total_points = 0
total_units = 0

for i in range(course_count):
    print("\nCourse", i + 1)

    course_name = input("Enter course code: ")
    units = int(input("Enter course units: "))
    grade = input("Enter grade (A, B, C, D, E, F): ").upper()

    grade_points = {
        "A": 5,
        "B": 4,
        "C": 3,
        "D": 2,
        "E": 1,
        "F": 0
    }

    if grade not in grade_points:
        print("Invalid grade. Please restart.")
        break

    total_points += grade_points[grade] * units
    total_units += units

else:
    if total_units > 0:
        gpa = total_points / total_units

        print("\n================================")
        print("         GPA REPORT")
        print("================================")
        print("Student:", student_name)
        print("Student ID:", student_id)
        print("Total Course Units:", total_units)
        print("Your GPA:", round(gpa, 2))
        print("================================")