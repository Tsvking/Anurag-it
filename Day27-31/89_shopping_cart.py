cart = (("Book", 250), ("Pen", 20), ("Bag", 800))
total = 0
for product_name, price in cart:
    print(product_name, price)
    total = total + price
print(total)
