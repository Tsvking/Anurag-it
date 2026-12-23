total_days = int(input("Enter total working days: "))
present_days = int(input("Enter present days: "))

if total_days <= 0:
    print("Total working days must be greater than zero.")
elif present_days < 0 or present_days > total_days:
    print("Present days must be between 0 and total working days.")
else:
    absent_days = total_days - present_days
    attendance = present_days / total_days * 100
    print(f"Present days: {present_days}")
    print(f"Absent days: {absent_days}")
    print(f"Attendance percentage: {attendance:.2f}%")
