first = [10, 20, 30, 40]
second = [20, 30, 50]

difference = []
for number in first:
    if number not in second and number not in difference:
        difference.append(number)

print("Only in first list:", difference)
