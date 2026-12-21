first_number = float(input("Enter the first number: "))
second_number = float(input("Enter the second number: "))

largest = first_number if first_number > second_number else second_number

print("Largest number:", largest)