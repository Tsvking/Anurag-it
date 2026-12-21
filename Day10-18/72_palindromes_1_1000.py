for number in range(1, 1001):
    digits = str(number)
    if digits == digits[::-1]:
        print(number)