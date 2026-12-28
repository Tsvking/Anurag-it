numbers = [1, 2, 2, 3, 4, 1, 5, 6]

best_length = 0
current_length = 1

for i in range(1, len(numbers)):
    if numbers[i] > numbers[i - 1]:
        current_length += 1
        best_length = max(best_length, current_length)
    else:
        current_length = 1

if numbers:
    best_length = max(best_length, current_length)

print("Longest increasing run:", best_length)
