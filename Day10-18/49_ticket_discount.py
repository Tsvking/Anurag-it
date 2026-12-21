age = int(input("Enter the ticket holder's age: "))
ticket_price = float(input("Enter the regular ticket price: "))

if age < 0 or ticket_price < 0:
    print("Age and ticket price cannot be negative.")
elif age < 12:
    final_price = ticket_price * 0.50
    print("Child ticket price:", final_price)
elif age >= 60:
    final_price = ticket_price * 0.70
    print("Senior ticket price:", final_price)
else:
    print("Regular ticket price:", ticket_price)