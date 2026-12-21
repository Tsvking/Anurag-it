number = abs(int(input("Enter an integer: ")))
digit_product = 1

for digit in str(number):
    digit_product *= int(digit)

print("Product of digits:", digit_product)