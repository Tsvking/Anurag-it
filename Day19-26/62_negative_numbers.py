numbers = [-2, 3, -1, 4, -5, 6, 0]

result = [number for number in numbers if number < 0]
result.extend(number for number in numbers if number >= 0)

print("Result:", result)
