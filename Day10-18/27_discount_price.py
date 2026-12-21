price = float(input("Enter the original price: "))
discount_percentage = float(input("Enter the discount percentage: "))

discount_amount = price * discount_percentage / 100
final_price = price - discount_amount

print("Discount amount:", discount_amount)
print("Final price:", final_price)