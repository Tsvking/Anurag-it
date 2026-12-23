late_days = int(input("Enter number of late-return days: "))

if late_days < 0:
    print("Late days cannot be negative.")
else:
    fine = late_days * 5
    print(f"Library fine: {fine:.2f}")
