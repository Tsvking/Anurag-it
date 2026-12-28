nested = [1, [2, 3], [4, [5, 6]], 7]

def flatten(values):
    result = []
    for value in values:
        if isinstance(value, list):
            result.extend(flatten(value))
        else:
            result.append(value)
    return result

print("Flattened:", flatten(nested))
