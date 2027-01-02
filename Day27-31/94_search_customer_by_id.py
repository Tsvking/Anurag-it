customers = ((101, "Ava", "Delhi"), (102, "Liam", "Mumbai"), (103, "Mia", "Chennai"))
search_id = 102
found = False
for customer_id, name, city in customers:
    if customer_id == search_id:
        print(customer_id, name, city)
        found = True
if not found:
    print("Customer not found")
