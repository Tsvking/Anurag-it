balance = 10000.0

while True:
    print("\n1. Balance check")
    print("2. Deposit")
    print("3. Withdrawal")
    print("4. Exit")
    choice = input("Choose an option: ")

    if choice == "1":
        print(f"Current balance: {balance:.2f}")
    elif choice == "2":
        amount = float(input("Enter deposit amount: "))
        if amount > 0:
            balance += amount
            print(f"Amount deposited. New balance: {balance:.2f}")
        else:
            print("Enter a valid deposit amount.")
    elif choice == "3":
        amount = float(input("Enter withdrawal amount: "))
        if amount <= 0:
            print("Enter a valid withdrawal amount.")
        elif amount > balance:
            print("Insufficient balance.")
        else:
            balance -= amount
            print(f"Amount withdrawn. New balance: {balance:.2f}")
    elif choice == "4":
        print("Thank you for using the ATM.")
        break
    else:
        print("Invalid option.")
