item_count = int(input("Enter number of products: "))
subtotal = 0

for item in range(1, item_count + 1):
    price = float(input(f"Enter price of product {item}: "))
    quantity = int(input(f"Enter quantity of product {item}: "))
    if price < 0 or quantity < 0:
        print("Price and quantity cannot be negative.")
        raise SystemExit
    subtotal += price * quantity

discount_percent = 10 if subtotal >= 5000 else 5 if subtotal >= 2000 else 0
discount = subtotal * discount_percent / 100
final_bill = subtotal - discount

print(f"Subtotal: {subtotal:.2f}")
print(f"Discount ({discount_percent}%): {discount:.2f}")
print(f"Final bill: {final_bill:.2f}")
