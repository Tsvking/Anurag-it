products = []
quantities = []
prices = []

while True:
    name = input("Enter product name or 'done' to finish: ")
    if name.lower() == "done":
        break

    quantity = int(input("Enter quantity: "))
    price = float(input("Enter price per item: "))
    products.append(name)
    quantities.append(quantity)
    prices.append(price)

subtotal = 0

for index in range(len(products)):
    item_total = quantities[index] * prices[index]
    subtotal += item_total
    print(products[index], "-", quantities[index], "x", prices[index], "=", item_total)

discount_percent = float(input("Enter discount percentage: "))
discount = subtotal * discount_percent / 100
final_bill = subtotal - discount

print("Subtotal:", subtotal)
print("Discount:", discount)
print("Final bill:", final_bill)
