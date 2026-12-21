income = float(input("Enter your annual income: "))

if income < 0:
    print("Income cannot be negative.")
elif income <= 250000:
    tax = 0
    print("Income tax:", tax)
elif income <= 500000:
    tax = (income - 250000) * 0.05
    print("Income tax:", tax)
elif income <= 1000000:
    tax = 12500 + (income - 500000) * 0.20
    print("Income tax:", tax)
else:
    tax = 112500 + (income - 1000000) * 0.30
    print("Income tax:", tax)