student_names = []
student_marks = []

while True:
    print("\n1. Add student")
    print("2. Display students")
    print("3. Show class average")
    print("4. Exit")
    choice = input("Choose an option: ")

    if choice == "1":
        name = input("Enter student name: ")
        mark = float(input("Enter student mark: "))
        student_names.append(name)
        student_marks.append(mark)
        print("Student added.")
    elif choice == "2":
        if len(student_names) == 0:
            print("No students to display.")
        else:
            for index in range(len(student_names)):
                print(student_names[index], "-", student_marks[index])
    elif choice == "3":
        if len(student_marks) == 0:
            print("No marks available.")
        else:
            average = sum(student_marks) / len(student_marks)
            print("Class average:", average)
    elif choice == "4":
        break
    else:
        print("Please choose a valid option.")
