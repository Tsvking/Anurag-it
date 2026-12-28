numbers = [1, 2, 4, 5, 6]
n = 6

expected_sum = n * (n + 1) // 2
missing = expected_sum - sum(numbers)

print("Missing number:", missing)
