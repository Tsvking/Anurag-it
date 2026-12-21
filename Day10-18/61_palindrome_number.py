number = int(input("Enter an integer: "))
digits = str(number)

if number >= 0 and digits == digits[::-1]:
    print(number, "is a palindrome.")
else:
    print(number, "is not a palindrome.")