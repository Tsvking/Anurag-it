numbers = [12, 25, 7, 30, 18, 42]

limit = int(input("Enter a number: "))
count = 0

for number in numbers:
    if number > limit:
        count += 1

print("Count greater than", limit, ":", count)
