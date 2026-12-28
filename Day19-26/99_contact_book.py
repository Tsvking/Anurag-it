contact_names = []
phone_numbers = []

while True:
    print("\n1. Search contacts")
    print("2. Add contact")
    print("3. Update contact")
    print("4. Delete contact")
    print("5. View contacts")
    print("6. Exit")
    choice = input("Choose an option: ")

    if choice == "1":
        name = input("Enter name to search: ")
        contact_index = -1
        for index in range(len(contact_names)):
            if contact_names[index].lower() == name.lower():
                contact_index = index
                break
        if contact_index == -1:
            print("Contact not found.")
        else:
            print(contact_names[contact_index], "-", phone_numbers[contact_index])
    elif choice == "2":
        name = input("Enter contact name: ")
        phone = input("Enter phone number: ")
        contact_names.append(name)
        phone_numbers.append(phone)
        print("Contact added.")
    elif choice == "3":
        name = input("Enter name to update: ")
        contact_index = -1
        for index in range(len(contact_names)):
            if contact_names[index].lower() == name.lower():
                contact_index = index
                break
        if contact_index == -1:
            print("Contact not found.")
        else:
            phone_numbers[contact_index] = input("Enter new phone number: ")
            print("Contact updated.")
    elif choice == "4":
        name = input("Enter name to delete: ")
        contact_index = -1
        for index in range(len(contact_names)):
            if contact_names[index].lower() == name.lower():
                contact_index = index
                break
        if contact_index == -1:
            print("Contact not found.")
        else:
            contact_names.pop(contact_index)
            phone_numbers.pop(contact_index)
            print("Contact deleted.")
    elif choice == "5":
        if len(contact_names) == 0:
            print("There are no contacts.")
        else:
            for index in range(len(contact_names)):
                print(contact_names[index], "-", phone_numbers[index])
    elif choice == "6":
        break
    else:
        print("Please choose a valid option.")
