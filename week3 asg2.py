class Library:
    def __init__(self):
        self.books = []   

    def add_book(self, book):
        self.books.append(book)
        print(f"{book} added.")

    def remove_book(self, book):
        if book in self.books:
            self.books.remove(book)
            print(f"{book} removed.")
        else:
            print("Book not found.")

    def issue_book(self, book):
        if book in self.books:
            self.books.remove(book)
            print(f"{book} issued.")
        else:
            print("Book unavailable.")

    def return_book(self, book):
        self.books.append(book)
        print(f"{book} returned.")

    def display_books(self):
        print("Available Books:", self.books)


lib=Library()
lib.add_book("Python")
lib.add_book("Java")
lib.display_books()

lib.issue_book("Python")
lib.display_books()

lib.return_book("Python")
lib.display_books()