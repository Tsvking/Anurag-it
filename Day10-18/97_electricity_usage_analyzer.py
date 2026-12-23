usage = []

for day in range(1, 8):
    consumption = float(input(f"Enter usage for day {day}: "))
    if consumption < 0:
        print("Usage cannot be negative.")
        raise SystemExit
    usage.append(consumption)

total = sum(usage)
average = total / 7
maximum = max(usage)
maximum_day = usage.index(maximum) + 1

print(f"Total usage: {total:.2f}")
print(f"Average usage: {average:.2f}")
print(f"Maximum usage: {maximum:.2f} on day {maximum_day}")
