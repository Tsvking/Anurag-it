number = int(input("Enter a non-negative integer: "))

if number < 0:
    print("Armstrong numbers must be non-negative.")
else:
    digits = str(number)
    power = len(digits)
    digit_sum = sum(int(digit) ** power for digit in digits)

    if digit_sum == number:
        print(number, "is an Armstrong number.")
    else:
        print(number, "is not an Armstrong number.")