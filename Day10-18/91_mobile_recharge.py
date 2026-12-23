plans = {
    "1": ("Data pack", 199),
    "2": ("Unlimited calls", 299),
    "3": ("Annual pack", 2999),
}

print("1. Data pack - 199")
print("2. Unlimited calls - 299")
print("3. Annual pack - 2999")

choice = input("Select a recharge plan: ")
if choice in plans:
    plan_name, amount = plans[choice]
    print(f"Selected plan: {plan_name}")
    print(f"Recharge amount: {amount:.2f}")
else:
    print("Invalid plan selection.")
