numbers = [-2, 1, -3, 4, -1, 2, 1, -5, 4]

current_sum = 0
maximum_sum = numbers[0] if numbers else 0

for number in numbers:
    current_sum = max(number, current_sum + number)
    maximum_sum = max(maximum_sum, current_sum)

print("Maximum subarray sum:", maximum_sum)
