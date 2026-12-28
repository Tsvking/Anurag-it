student_names = []
attendance_records = []

student_count = int(input("Enter number of students: "))
school_days = int(input("Enter number of school days: "))

for student_number in range(student_count):
    name = input("Enter student name: ")
    student_names.append(name)
    student_attendance = []

    for day in range(school_days):
        status = input("Enter P for present or A for absent: ").upper()
        student_attendance.append(status)

    attendance_records.append(student_attendance)

for index in range(len(student_names)):
    present_days = attendance_records[index].count("P")
    if school_days == 0:
        percentage = 0
    else:
        percentage = present_days / school_days * 100
    print(student_names[index], "-", percentage, "% attendance")
