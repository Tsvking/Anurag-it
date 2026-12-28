first = [1, 2, 3, 4]
second = [3, 4, 5, 6]

union = []
for number in first + second:
    if number not in union:
        union.append(number)

print("Union:", union)
