first = [1, 4, 7, 9]
second = [2, 3, 8, 10]

merged = []
i = 0
j = 0

while i < len(first) and j < len(second):
    if first[i] <= second[j]:
        merged.append(first[i])
        i += 1
    else:
        merged.append(second[j])
        j += 1

while i < len(first):
    merged.append(first[i])
    i += 1

while j < len(second):
    merged.append(second[j])
    j += 1

print("Merged list:", merged)
