mixed_values = [10, "hello", 3.5, "25", 20, "python"]
numbers = [value for value in mixed_values if isinstance(value, (int, float))]

print("Numeric values:", numbers)
