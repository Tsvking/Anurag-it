numbers = [4, 5, 1, 2, 4, 5]

seen = set()
first = None
for number in numbers:
    if number in seen:
        first = number
        break
    seen.add(number)

print("First repeating:", first)
