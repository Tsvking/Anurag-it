first_tuple = (1, 2, 3, 4)
second_tuple = (3, 4, 5, 6)
unique_elements = []
for value in first_tuple + second_tuple:
    if value not in unique_elements:
        unique_elements.append(value)
print(tuple(unique_elements))
