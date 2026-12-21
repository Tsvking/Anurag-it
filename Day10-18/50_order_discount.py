order_amount = float(input("Enter the order amount: "))

if order_amount < 0:
    print("Order amount cannot be negative.")
elif order_amount >= 1000:
    discount = order_amount * 0.10
    final_amount = order_amount - discount
    print("Discount:", discount)
    print("Final bill:", final_amount)
elif order_amount >= 500:
    discount = order_amount * 0.05
    final_amount = order_amount - discount
    print("Discount:", discount)
    print("Final bill:", final_amount)
else:
    print("Discount:", 0)
    print("Final bill:", order_amount)