nested_tuple = ((1, 2), (3, 4), (5, 6))
total_values = 0
for row in nested_tuple:
    for value in row:
        total_values = total_values + 1
print(total_values)
