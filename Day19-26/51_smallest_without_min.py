numbers = [45, 12, 78, 23, 56]

smallest = numbers[0]
for number in numbers:
    if number < smallest:
        smallest = number

print("Smallest:", smallest)
