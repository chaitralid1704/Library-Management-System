from library import Library
from book import PhysicalBook, EBook
from user import User


def main():
    library = Library()

    while True:
        print("\n--- LIBRARY MANAGEMENT SYSTEM ---")
        print("1. Add Physical Book")
        print("2. Add EBook")
        print("3. Add User")
        print("4. Search Book")
        print("5. Borrow Book")
        print("6. Return Book")
        print("7. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            library.add_book(
                PhysicalBook(
                    input("Book ID: "),
                    input("Title: "),
                    input("Author: "),
                    input("Shelf No: ")
                )
            )

        elif choice == "2":
            library.add_book(
                EBook(
                    input("Book ID: "),
                    input("Title: "),
                    input("Author: "),
                    input("File Size (MB): ")
                )
            )

        elif choice == "3":
            library.add_user(User(input("User ID: "), input("Name: ")))

        elif choice == "4":
            library.search_book(input("Enter title or author: "))

        elif choice == "5":
            library.borrow_book(input("User ID: "), input("Book ID: "))

        elif choice == "6":
            library.return_book(input("User ID: "), input("Book ID: "))

        elif choice == "7":
            print("Exiting system.")
            break

        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
