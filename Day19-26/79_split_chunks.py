numbers = [1, 2, 3, 4, 5, 6, 7]
chunk_size = 3

chunks = [
    numbers[i:i + chunk_size]
    for i in range(0, len(numbers), chunk_size)
]

print("Chunks:", chunks)
