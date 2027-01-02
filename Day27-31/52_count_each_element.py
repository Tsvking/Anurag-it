numbers = (1, 2, 2, 3, 3, 3)
seen_numbers = ()
for number in numbers:
    if number not in seen_numbers:
        print(number, numbers.count(number))
        seen_numbers = seen_numbers + (number,)
