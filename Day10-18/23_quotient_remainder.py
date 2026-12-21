dividend = int(input("Enter the dividend: "))
divisor = int(input("Enter the divisor: "))

if divisor != 0:
    quotient = dividend // divisor
    remainder = dividend % divisor
    print("Quotient:", quotient)
    print("Remainder:", remainder)
else:
    print("The divisor cannot be zero.")