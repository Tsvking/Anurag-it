tasks = []

while True:
    print("\n1. Add task")
    print("2. View tasks")
    print("3. Complete task")
    print("4. Delete task")
    print("5. Exit")
    choice = input("Choose an option: ")

    if choice == "1":
        task = input("Enter a task: ")
        tasks.append([task, False])
        print("Task added.")
    elif choice == "2":
        if len(tasks) == 0:
            print("There are no tasks.")
        else:
            for index in range(len(tasks)):
                if tasks[index][1]:
                    status = "Complete"
                else:
                    status = "Not complete"
                print(index + 1, tasks[index][0], "-", status)
    elif choice == "3":
        task_number = int(input("Enter the task number to complete: "))
        if 1 <= task_number <= len(tasks):
            tasks[task_number - 1][1] = True
            print("Task completed.")
        else:
            print("Task number not found.")
    elif choice == "4":
        task_number = int(input("Enter the task number to delete: "))
        if 1 <= task_number <= len(tasks):
            tasks.pop(task_number - 1)
            print("Task deleted.")
        else:
            print("Task number not found.")
    elif choice == "5":
        break
    else:
        print("Please choose a valid option.")
