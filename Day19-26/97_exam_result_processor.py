student_names = []
student_marks = []
student_totals = []
student_averages = []

student_count = int(input("Enter number of students: "))
subject_count = int(input("Enter number of subjects: "))

for student_number in range(student_count):
    name = input("Enter student name: ")
    marks = []

    for subject_number in range(subject_count):
        mark = float(input("Enter mark: "))
        marks.append(mark)

    total = sum(marks)
    if subject_count == 0:
        average = 0
    else:
        average = total / subject_count

    student_names.append(name)
    student_marks.append(marks)
    student_totals.append(total)
    student_averages.append(average)

for index in range(len(student_names)):
    average = student_averages[index]
    if average >= 90:
        grade = "A"
    elif average >= 80:
        grade = "B"
    elif average >= 70:
        grade = "C"
    elif average >= 60:
        grade = "D"
    else:
        grade = "F"

    rank = sorted(student_totals, reverse=True).index(student_totals[index]) + 1
    print(
        student_names[index],
        "- Total:", student_totals[index],
        "Average:", average,
        "Grade:", grade,
        "Rank:", rank
    )
