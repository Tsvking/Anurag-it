descriptions = []
categories = []
amounts = []

while True:
    description = input("Enter expense description or 'done' to finish: ")
    if description.lower() == "done":
        break

    category = input("Enter expense category: ")
    amount = float(input("Enter expense amount: "))
    descriptions.append(description)
    categories.append(category)
    amounts.append(amount)

print("Total spending:", sum(amounts))
category_names = []
category_totals = []

for index in range(len(categories)):
    category = categories[index]
    if category in category_names:
        category_index = category_names.index(category)
        category_totals[category_index] += amounts[index]
    else:
        category_names.append(category)
        category_totals.append(amounts[index])

print("Spending by category:")
for index in range(len(category_names)):
    print(category_names[index], "-", category_totals[index])

print("Expenses:")
for index in range(len(descriptions)):
    print(descriptions[index], "-", categories[index], "-", amounts[index])
