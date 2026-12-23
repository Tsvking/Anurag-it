balance = 0.0

while True:
    print("\n1. Add money")
    print("2. Spend money")
    print("3. Check balance")
    print("4. Exit")
    choice = input("Choose an option: ")

    if choice == "1":
        amount = float(input("Enter amount to add: "))
        if amount > 0:
            balance += amount
            print(f"Money added. Balance: {balance:.2f}")
        else:
            print("Enter a valid amount.")
    elif choice == "2":
        amount = float(input("Enter amount to spend: "))
        if amount <= 0:
            print("Enter a valid amount.")
        elif amount > balance:
            print("Insufficient balance.")
        else:
            balance -= amount
            print(f"Payment successful. Balance: {balance:.2f}")
    elif choice == "3":
        print(f"Wallet balance: {balance:.2f}")
    elif choice == "4":
        print("Thank you.")
        break
    else:
        print("Invalid option.")
