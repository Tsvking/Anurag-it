numbers = [1, 2, 3, 4, 5]

is_sorted = all(numbers[i] <= numbers[i + 1] for i in range(len(numbers) - 1))

print("Is sorted:", is_sorted)
