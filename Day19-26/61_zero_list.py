numbers = [0, 1, 0, 3, 12, 0, 4]

result = [number for number in numbers if number != 0]
result.extend([0] * numbers.count(0))

print("Result:", result)