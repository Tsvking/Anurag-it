matrix = [
    [1, 8, 3],
    [4, 5, 9],
    [7, 2, 6]
]
largest_in_columns = [
    max(row[column] for row in matrix)
    for column in range(len(matrix[0]))
]

print("Largest element in each column:", largest_in_columns)
