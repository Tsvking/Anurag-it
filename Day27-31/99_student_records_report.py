student_records = [["Ava", [85, 90, 88]], ["Liam", [78, 82, 80]], ["Mia", [92, 95, 94]]]
student_tuples = []
for record in student_records:
    student_tuples.append((record[0], tuple(record[1])))
for name, marks in student_tuples:
    total = sum(marks)
    average = total / len(marks)
    print(name, marks, total, average)
