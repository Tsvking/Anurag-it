employee_names = []
salaries = []

while True:
    name = input("Enter employee name or 'done' to finish: ")
    if name.lower() == "done":
        break

    salary = float(input("Enter employee salary: "))
    employee_names.append(name)
    salaries.append(salary)

if len(salaries) == 0:
    print("No employee salaries were entered.")
else:
    total = sum(salaries)
    average = total / len(salaries)

    print("Total salaries:", total)
    print("Average salary:", average)
    print("Highest salary:", max(salaries))
    print("Lowest salary:", min(salaries))
    print("Employees above average:")

    for index in range(len(salaries)):
        if salaries[index] > average:
            print(employee_names[index], "-", salaries[index])
