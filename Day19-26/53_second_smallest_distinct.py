numbers = [10, 5, 5, 20, 3, 3]

distinct = []
for number in numbers:
    if number not in distinct:
        distinct.append(number)

smallest = None
second_smallest = None

for number in distinct:
    if smallest is None or number < smallest:
        second_smallest = smallest
        smallest = number
    elif second_smallest is None or number < second_smallest:
        second_smallest = number

if second_smallest is None:
    print("There is no second smallest distinct value.")
else:
    print("Second smallest distinct:", second_smallest)
