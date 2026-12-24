numbers = [45, 12, 78, 23, 56]

largest = numbers[0]
for number in numbers:
    if number > largest:
        largest = number

print("Largest:", largest)
