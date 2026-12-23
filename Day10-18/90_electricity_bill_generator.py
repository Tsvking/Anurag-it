units = float(input("Enter units consumed: "))

if units < 0:
    print("Units cannot be negative.")
    raise SystemExit

bill = 0
remaining = units

for slab_units, rate in [(100, 5), (200, 7)]:
    used = min(remaining, slab_units)
    bill += used * rate
    remaining -= used
    if remaining <= 0:
        break

if remaining > 0:
    bill += remaining * 10

print(f"Electricity bill: {bill:.2f}")
