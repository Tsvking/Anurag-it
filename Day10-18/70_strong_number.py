number = int(input("Enter a non-negative integer: "))

if number < 0:
    print("Strong numbers must be non-negative.")
else:
    digit_factorial_sum = 0

    for digit in str(number):
        factorial = 1
        for value in range(1, int(digit) + 1):
            factorial *= value
        digit_factorial_sum += factorial

    if digit_factorial_sum == number:
        print(number, "is a strong number.")
    else:
        print(number, "is not a strong number.")