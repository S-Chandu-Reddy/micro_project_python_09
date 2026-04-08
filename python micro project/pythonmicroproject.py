# Simple Library Management System

library = []

def display_books():
    if not library:
        print("\n📭 No books in library")
    else:
        print("\n📚 Books in Library:")
        for i, book in enumerate(library, start=1):
            print(f"{i}. {book['name']} - {book['status']}")

def add_book():
    name = input("Enter book name: ")
    library.append({"name": name, "status": "Available"})
    print(f"✅ '{name}' added successfully!")

def remove_book():
    name = input("Enter book name to remove: ")
    for book in library:
        if book["name"].lower() == name.lower():
            library.remove(book)
            print(f"❌ '{name}' removed successfully!")
            return
    print("⚠️ Book not found!")

def issue_book():
    name = input("Enter book name to issue: ")
    for book in library:
        if book["name"].lower() == name.lower():
            if book["status"] == "Available":
                book["status"] = "Issued"
                print(f"📤 '{name}' issued successfully!")
            else:
                print("⚠️ Book already issued!")
            return
    print("⚠️ Book not found!")

def return_book():
    name = input("Enter book name to return: ")
    for book in library:
        if book["name"].lower() == name.lower():
            if book["status"] == "Issued":
                book["status"] = "Available"
                print(f"📥 '{name}' returned successfully!")
            else:
                print("⚠️ Book was not issued!")
            return
    print("⚠️ Book not found!")

# Main Menu
while True:
    print("\n====== 📖 LIBRARY MENU ======")
    print("1. Add Book")
    print("2. Remove Book")
    print("3. Issue Book")
    print("4. Return Book")
    print("5. View Books")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_book()
    elif choice == "2":
        remove_book()
    elif choice == "3":
        issue_book()
    elif choice == "4":
        return_book()
    elif choice == "5":
        display_books()
    elif choice == "6":
        print("👋 Exiting... Thank you!")
        break
    else:
        print("⚠️ Invalid choice, try again!")