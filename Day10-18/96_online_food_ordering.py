menu = {
    "1": ("Pizza", 250),
    "2": ("Burger", 120),
    "3": ("Sandwich", 100),
    "4": ("Coffee", 80),
}

print("Menu:")
for code, (name, price) in menu.items():
    print(f"{code}. {name} - {price:.2f}")

choices = input("Enter item numbers separated by commas: ")
subtotal = 0

for choice in choices.split(","):
    choice = choice.strip()
    if choice not in menu:
        print(f"Invalid item: {choice}")
        raise SystemExit
    quantity = int(input(f"Enter quantity for {menu[choice][0]}: "))
    if quantity < 0:
        print("Quantity cannot be negative.")
        raise SystemExit
    subtotal += menu[choice][1] * quantity

print(f"Final bill: {subtotal:.2f}")
