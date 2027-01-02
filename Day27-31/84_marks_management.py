marks = (85, 90, 78, 92)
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
print(total)
print(average)
print(grade)
