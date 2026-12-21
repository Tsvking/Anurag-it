number = abs(int(input("Enter an integer: ")))
digit_frequency = {}

for digit in str(number):
    digit_frequency[digit] = digit_frequency.get(digit, 0) + 1

for digit in sorted(digit_frequency):
    print(f"{digit}: {digit_frequency[digit]}")