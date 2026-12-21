n = int(input("Enter a non-negative integer: "))

if n < 0:
    print("Please enter a non-negative integer.")
else:
    total = 0
    for number in range(1, n + 1):
        total += number
    print("Sum:", total)