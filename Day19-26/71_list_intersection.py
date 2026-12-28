first = [1, 2, 2, 3, 4]
second = [2, 2, 3, 5]

intersection = []
available = second.copy()
for number in first:
    if number in available:
        intersection.append(number)
        available.remove(number)

print("Intersection:", intersection)
