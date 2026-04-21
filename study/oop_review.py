def log_call(func):
    def wrapper(*args, **kwargs):
        print(f"Called: {func.__name__}")
        return func(*args, **kwargs)
    return wrapper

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
    def title_upper(self):
        return self._title.upper()

    @property
    def author(self):
        return self._author

    @property
    def year(self):
        return self._year

    @property
    def isbn(self):
        return self._isbn

    @classmethod
    def from_dict(cls, data: dict):
        return cls(
            title=data["title"],
            author=data["author"],
            year=data["year"],
            isbn=data["isbn"],
        )

    @log_call
    def is_classic(self):
        return self._year < 1950

    @log_call
    def short_description(self):
        book_description = f"{self._title} was made on {self.year} by {self.author}"
        return book_description

class Library:
    def __init__(self):
        self._books = []

    @log_call
    def add_book(self, book: Book) -> list:
        self._books.append(book)
        return self._books

    @log_call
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

print(book1.title_upper)  # PERCY JACKSON

book3 = Book.from_dict({"title": "1984", "author": "Orwell", "year": 1949, "isbn": "789"})
print(book3)              # Book(title = '1984', year = 1949)
print(book3.is_classic()) # True
