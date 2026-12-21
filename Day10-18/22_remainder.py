dividend = int(input("Enter the dividend: "))
divisor = int(input("Enter the divisor: "))

if divisor != 0:
    remainder = dividend - (dividend // divisor) * divisor
    print("Remainder:", remainder)
else:
    print("The divisor cannot be zero.")