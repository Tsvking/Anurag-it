numbers = [1, 2, 3, 7, 5]
target = 5

sublists = []
for start in range(len(numbers)):
    total = 0
    for end in range(start, len(numbers)):
        total += numbers[end]
        if total == target:
            sublists.append(numbers[start:end + 1])

print("Sublists:", sublists)
