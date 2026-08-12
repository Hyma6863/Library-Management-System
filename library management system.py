print("====================")
print("Library Management System")
print("====================")
book = []
while True:
    print("1. Add Book")
    print("2. View Books")
    print("3. Search Book")
    print("4. Exit")
    choice = input("Enter your choice:")
    if choice == '1':
        title = input("Enter book title:")
        author = input("Enter book author:")
        book.append({"title": title, "author": author})
    elif choice == '2':
        for b in book:
            print(f"Title: {b['title']}, Author: {b['author']}")
    elif choice == '3':
        search_title = input("Enter book title to search:")
        for b in book:
            if b['title'] == search_title:
                print(f"Title: {b['title']}, Author: {b['author']}")
                break
        else:
            print("Book not found.")
    elif choice == '4':
        break
    else:
        print("Invalid choice.")