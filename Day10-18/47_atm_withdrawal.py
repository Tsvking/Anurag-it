balance = float(input("Enter your account balance: "))
amount = int(input("Enter the withdrawal amount: "))

if amount <= 0:
    print("Enter a valid withdrawal amount.")
elif amount % 100 != 0:
    print("The amount must be a multiple of 100.")
elif amount > balance:
    print("Insufficient balance.")
else:
    print("Withdrawal approved.")
    print("Remaining balance:", balance - amount)