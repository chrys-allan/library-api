class Book:
    def __init__(self, title: str, author: str, year: int, isbn: str):
        self._title = title
        self._author = author
        self._year = year
        self._isbn = isbn

    def __repr__(self):
        return f"Book(title = '{self._title}', year = {self._year})"
    @property
    def title(self):
        return self._title

    @property
    def author(self):
        return self._author

    @property
    def year(self):
        return self._year

    @property
    def isbn(self):
        return self._isbn

    def is_classic(self):
        return self._year < 1950

    def short_description(self):
        book_description = f"{self._title} was made on {self.year} by {self.author}"
        return book_description

class Library:
    def __init__(self):
        self._books = []

    def add_book(self, book: Book) -> list:
        self._books.append(book)
        return self._books

    def find_by_isbn(self, isbn: int) -> None:
        for book in self._books:
            if isbn == book.isbn:
                return book
        return None

    def list_all(self) -> list:
        return self._books

lib = Library()
book1 = Book("Percy Jackson", "Rick Riordan", 2011, "123")
book2 = Book("Dom Quixote", "Cervantes", 1605, "456")

lib.add_book(book1)
lib.add_book(book2)

print(lib.list_all())
print(lib.find_by_isbn("123"))
print(lib.find_by_isbn("999"))
print(book2.is_classic())
print(book2.short_description())
