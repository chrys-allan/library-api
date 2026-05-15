def book_pages_generator(books, page_size=10):
    for i in range(0, len(books), page_size):
        yield books[i : i + page_size]


books = [f"Book {i}" for i in range(1, 26)]

# Usa o gerador
for page_number, page in enumerate(book_pages_generator(books), start=1):
    print(f"Page {page_number}: {page}")

fruits = ["apple", "banana", "cherry"]
for i, fruit in enumerate(fruits):
    print(f"{i}: {fruit}")

names = ["Rick", "Tolkien", "Orwell"]
books = ["Percy Jackson", "Lord of the Rings", "1984"]
for name, book in zip(names, books):
    print(f"{name} wrote {book}")
