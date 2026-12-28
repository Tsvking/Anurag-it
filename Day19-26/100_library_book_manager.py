book_titles = []
book_authors = []
book_available = []

while True:
    print("\n1. Add book")
    print("2. Search book")
    print("3. Issue book")
    print("4. Return book")
    print("5. View books")
    print("6. Exit")
    choice = input("Choose an option: ")

    if choice == "1":
        title = input("Enter book title: ")
        author = input("Enter author: ")
        book_titles.append(title)
        book_authors.append(author)
        book_available.append(True)
        print("Book added.")
    elif choice == "2" or choice == "3" or choice == "4":
        title = input("Enter book title: ")
        book_index = -1
        for index in range(len(book_titles)):
            if book_titles[index].lower() == title.lower():
                book_index = index
                break

        if book_index == -1:
            print("Book not found.")
        elif choice == "2":
            if book_available[book_index]:
                status = "Available"
            else:
                status = "Issued"
            print(book_titles[book_index], "-", book_authors[book_index], "-", status)
        elif choice == "3":
            if book_available[book_index]:
                book_available[book_index] = False
                print("Book issued.")
            else:
                print("Book is already issued.")
        elif choice == "4":
            if book_available[book_index]:
                print("Book is already available.")
            else:
                book_available[book_index] = True
                print("Book returned.")
    elif choice == "5":
        if len(book_titles) == 0:
            print("There are no books.")
        else:
            for index in range(len(book_titles)):
                if book_available[index]:
                    status = "Available"
                else:
                    status = "Issued"
                print(book_titles[index], "-", book_authors[index], "-", status)
    elif choice == "6":
        break
    else:
        print("Please choose a valid option.")
