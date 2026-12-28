matrix = [
    [1, 2, 3],
    [4, 5, 6]
]

transposed = [
    [matrix[row][column] for row in range(len(matrix))]
    for column in range(len(matrix[0]))
]

print("Transposed:", transposed)
