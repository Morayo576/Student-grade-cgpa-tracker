print("================================")
print("   STUDENT GRADE & CGPA TRACKER")
print("================================")

student_name = input("Enter your name: ")
student_id = input("Enter your student ID: ")

grade_points = {
    "A": 5,
    "B": 4,
    "C": 3,
    "D": 2,
    "E": 1,
    "F": 0
}

total_points = 0
total_units = 0
course_records = []

while True:
    try:
        semesters = int(input("\nHow many semesters? "))
        if semesters > 0:
            break
        print("Enter at least 1 semester.")
    except ValueError:
        print("Please enter a valid number.")

for semester in range(1, semesters + 1):

    print("\n========== SEMESTER", semester, "==========")

    while True:
        try:
            course_count = int(input("How many courses? "))
            if course_count > 0:
                break
            print("Enter at least 1 course.")
        except ValueError:
            print("Please enter a valid number.")

    semester_points = 0
    semester_units = 0

    for i in range(course_count):

        print("\nCourse", i + 1)

        course_name = input("Course code: ")

        while True:
            try:
                units = int(input("Course units: "))
                if units > 0:
                    break
                print("Units must be greater than zero.")
            except ValueError:
                print("Enter a valid number.")

        while True:
            grade = input("Grade (A-F): ").upper()

            if grade in grade_points:
                break

            print("Invalid grade. Enter A, B, C, D, E or F.")

        points = grade_points[grade] * units
        course_records .append({
            "Semester": semester,
            "Course": course_name,
            "Units": units,
            "Grade": grade,
            "Points": points
        })

        semester_points += points
        semester_units += units

    semester_gpa = semester_points / semester_units

    total_points += semester_points
    total_units += semester_units

    print("\nSemester GPA:", round(semester_gpa, 2))

cgpa = total_points / total_units

print("\n================================")
print("          FINAL REPORT")
print("================================")
print("Student:", student_name)
print("Student ID:", student_id)
print("Total semesters:", semesters)
print("Total course units:", total_units)
print("Cumulative GPA (CGPA):", round(cgpa, 2))
print("================================")
print("\n========== COURSE RESULTS ==========")
print("Semester | Course | Units | Grade | Points")
print("------------------------------------")

for record in course_records:
    print(
        record["Semester"], "|",
        record["Course"], "|",
        record["Units"], "|",
        record["Grade"], "|",
        record["Points"]
    )
print("Thank you for using the tracker!")