class Book:
    def __init__(self, book_id, title, author):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.is_borrowed = False

    def borrow(self):
        if not self.is_borrowed:
            self.is_borrowed = True
            return True
        return False

    def return_book(self):
        self.is_borrowed = False


class PhysicalBook(Book):
    def __init__(self, book_id, title, author, shelf_no):
        super().__init__(book_id, title, author)
        self.shelf_no = shelf_no
        self.type = "Physical"


class EBook(Book):
    def __init__(self, book_id, title, author, file_size):
        super().__init__(book_id, title, author)
        self.file_size = file_size
        self.type = "EBook"
