import json
import os
from book import Book, PhysicalBook, EBook
from user import User


class Library:
    def __init__(self):
        self.books = {}
        self.users = {}
        self.load_data()

    def add_book(self, book):
        self.books[book.book_id] = book
        self.save_data()

    def add_user(self, user):
        self.users[user.user_id] = user
        self.save_data()

    def search_book(self, keyword):
        for book in self.books.values():
            if keyword.lower() in book.title.lower() or keyword.lower() in book.author.lower():
                status = "Borrowed" if book.is_borrowed else "Available"
                print(f"{book.book_id} | {book.title} | {book.author} | {status}")

    def borrow_book(self, user_id, book_id):
        if user_id in self.users and book_id in self.books:
            book = self.books[book_id]
            user = self.users[user_id]
            if book.borrow():
                user.borrow_book(book_id)
                self.save_data()
                print("Book borrowed successfully.")
            else:
                print("Book already borrowed.")

    def return_book(self, user_id, book_id):
        if user_id in self.users and book_id in self.books:
            self.books[book_id].return_book()
            self.users[user_id].return_book(book_id)
            self.save_data()
            print("Book returned successfully.")

    def save_data(self):
        data = {
            "books": {bid: book.__dict__ for bid, book in self.books.items()},
            "users": {uid: user.__dict__ for uid, user in self.users.items()}
        }
        with open("data.json", "w") as file:
            json.dump(data, file, indent=4)

    def load_data(self):
        if not os.path.exists("data.json"):
            return

        with open("data.json", "r") as file:
            data = json.load(file)

        for bid, b in data.get("books", {}).items():
            if b.get("type") == "Physical":
                book = PhysicalBook(bid, b["title"], b["author"], b["shelf_no"])
            elif b.get("type") == "EBook":
                book = EBook(bid, b["title"], b["author"], b["file_size"])
            else:
                book = Book(bid, b["title"], b["author"])

            book.is_borrowed = b["is_borrowed"]
            self.books[bid] = book

        for uid, u in data.get("users", {}).items():
            user = User(uid, u["name"])
            user.borrowed_books = u["borrowed_books"]
            self.users[uid] = user
