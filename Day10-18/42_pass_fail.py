marks = float(input("Enter the student's marks: "))

if marks < 0 or marks > 100:
    print("Marks must be between 0 and 100.")
elif marks >= 40:
    print("The student passed.")
else:
    print("The student failed.")