basic_salary = float(input("Enter basic salary: "))
hra = float(input("Enter HRA: "))
allowances = float(input("Enter other allowances: "))
tax = float(input("Enter tax deduction: "))
insurance = float(input("Enter insurance deduction: "))

gross_salary = basic_salary + hra + allowances
deductions = tax + insurance
net_salary = gross_salary - deductions

print(f"Gross salary: {gross_salary:.2f}")
print(f"Total deductions: {deductions:.2f}")
print(f"Net salary: {net_salary:.2f}")