first = int(input("Enter the first integer: "))
second = int(input("Enter the second integer: "))

if first == 0 or second == 0:
    lcm = 0
else:
    a, b = abs(first), abs(second)
    while b != 0:
        a, b = b, a % b
    lcm = abs(first * second) // a

print("LCM:", lcm)