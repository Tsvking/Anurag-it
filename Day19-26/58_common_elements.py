first = [10, 20, 30, 40]
second = [20, 40, 50, 60]

common = []
for number in first:
    if number in second and number not in common:
        common.append(number)

print("Common elements:", common)
