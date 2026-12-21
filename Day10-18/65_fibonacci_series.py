terms = int(input("Enter the number of Fibonacci terms: "))

if terms < 0:
    print("Please enter a non-negative number of terms.")
elif terms == 0:
    print("No terms to display.")
else:
    first, second = 0, 1
    for _ in range(terms):
        print(first, end=" ")
        first, second = second, first + second
    print()