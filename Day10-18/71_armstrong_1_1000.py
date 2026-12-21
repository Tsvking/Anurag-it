for number in range(1, 1001):
    digits = str(number)
    power = len(digits)
    digit_sum = sum(int(digit) ** power for digit in digits)

    if digit_sum == number:
        print(number)