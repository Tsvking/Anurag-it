students = (
    ("Ava", 16, (90, 85, 92)),
    ("Liam", 17, (78, 82, 80)),
    ("Mia", 16, (95, 94, 98))
)
results = []
for name, age, marks in students:
    total = sum(marks)
    average = total / len(marks)
    if average >= 90:
        grade = "A"
    elif average >= 80:
        grade = "B"
    elif average >= 70:
        grade = "C"
    else:
        grade = "D"
    results.append((name, age, marks, total, average, grade))
for result in results:
    rank = 1
    for other_result in results:
        if other_result[3] > result[3]:
            rank = rank + 1
    print(rank, result[0], result[1], result[2], result[3], result[4], result[5])
