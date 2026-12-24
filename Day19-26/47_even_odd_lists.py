numbers = [10, 21, 32, 43, 54, 65]

even_numbers = []
odd_numbers = []

for number in numbers:
    if number % 2 == 0:
        even_numbers.append(number)
    else:
        odd_numbers.append(number)

print("Even:", even_numbers)
print("Odd:", odd_numbers)
