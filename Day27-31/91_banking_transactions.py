transactions = (("deposit", 1000), ("withdrawal", -250), ("deposit", 500), ("withdrawal", -100))
balance = 0
for transaction, amount in transactions:
    balance = balance + amount
print(balance)
