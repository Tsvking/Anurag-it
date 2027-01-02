students = (("Ava", 90), ("Liam", 85), ("Mia", 95), ("Noah", 88), ("Emma", 92))
highest_student = students[0]
for student in students:
    if student[1] > highest_student[1]:
        highest_student = student
print(highest_student[0])
