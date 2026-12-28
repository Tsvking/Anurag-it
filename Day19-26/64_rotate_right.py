numbers = [1, 2, 3, 4, 5, 6]
k = 2

k %= len(numbers)
rotated = numbers[-k:] + numbers[:-k] if k else numbers.copy()

print("Rotated right:", rotated)
