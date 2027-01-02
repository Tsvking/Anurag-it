nested_tuple = ((1, 2), (3, 4), (5, 6))
list_of_lists = []
for row in nested_tuple:
    list_of_lists.append(list(row))
print(list_of_lists)
