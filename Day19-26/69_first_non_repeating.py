numbers = [4, 5, 1, 2, 4, 5]

counts = {}
for number in numbers:
    counts[number] = counts.get(number, 0) + 1

first = next((number for number in numbers if counts[number] == 1), None)

print("First non-repeating:", first)
