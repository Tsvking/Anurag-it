products = []
stock_quantities = []

while True:
    print("\n1. Add product")
    print("2. View inventory")
    print("3. Record purchase")
    print("4. Record sale")
    print("5. Exit")
    choice = input("Choose an option: ")

    if choice == "1":
        name = input("Enter product name: ")
        quantity = int(input("Enter starting stock: "))
        products.append(name)
        stock_quantities.append(quantity)
        print("Product added.")
    elif choice == "2":
        if len(products) == 0:
            print("Inventory is empty.")
        else:
            for index in range(len(products)):
                print(products[index], "-", stock_quantities[index], "in stock")
    elif choice == "3" or choice == "4":
        name = input("Enter product name: ")
        product_index = -1

        for index in range(len(products)):
            if products[index].lower() == name.lower():
                product_index = index
                break

        if product_index == -1:
            print("Product not found.")
        else:
            quantity = int(input("Enter quantity: "))
            if choice == "3":
                stock_quantities[product_index] += quantity
                print("Purchase recorded.")
            elif quantity <= stock_quantities[product_index]:
                stock_quantities[product_index] -= quantity
                print("Sale recorded.")
            else:
                print("Not enough stock for this sale.")
    elif choice == "5":
        break
    else:
        print("Please choose a valid option.")
