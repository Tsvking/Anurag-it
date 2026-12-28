numbers = [1, 3, 4, 2, 2]

duplicate = None
seen = set()
for number in numbers:
    if number in seen:
        duplicate = number
        break
    seen.add(number)

print("Duplicate number:", duplicate)
