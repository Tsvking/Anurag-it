first_tuple = (1, 2, 3, 4, 5)
second_tuple = (3, 4, 5, 6, 7)
common_elements = []
for value in first_tuple:
    if value in second_tuple and value not in common_elements:
        common_elements.append(value)
print(tuple(common_elements))
