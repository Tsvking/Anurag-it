values = (1, 2, 3, 4)
all_integers = True
for value in values:
    if type(value) != int:
        all_integers = False
print(all_integers)
