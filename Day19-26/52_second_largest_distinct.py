numbers = [10, 20, 20, 5, 30, 30]

distinct = []
for number in numbers:
    if number not in distinct:
        distinct.append(number)

largest = None
second_largest = None

for number in distinct:
    if largest is None or number > largest:
        second_largest = largest
        largest = number
    elif second_largest is None or number > second_largest:
        second_largest = number

if second_largest is None:
    print("There is no second largest distinct value.")
else:
    print("Second largest distinct:", second_largest)
