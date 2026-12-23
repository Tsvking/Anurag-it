principal = float(input("Enter principal amount: "))
rate = float(input("Enter annual interest rate (%): "))
time = float(input("Enter time in years: "))

simple_interest = principal * rate * time / 100
compound_interest = principal * ((1 + rate / 100) ** time - 1)

print(f"Simple interest: {simple_interest:.2f}")
print(f"Simple interest amount: {principal + simple_interest:.2f}")
print(f"Compound interest: {compound_interest:.2f}")
print(f"Compound interest amount: {principal + compound_interest:.2f}")
