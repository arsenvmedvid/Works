class Book:
    def __init__(self, name, author, count):
        self.name = name
        self.author = author
        self.count = count

    def __str__(self):
        return f"'{self.name}' - {self.author} ({self.count} шт.)"


class Library:
    def __init__(self):
        self.books = {}

    def add_book(self, new_book):
        if new_book.name in self.books:
            self.books[new_book.name].count += new_book.count
        else:
            self.books[new_book.name] = new_book

    def user_take_book(self, name):
        book = self.books.get(name)
        
        if book and book.count > 0:
            book.count -= 1
            print(f"Ви взяли: {name}")
        else:
            print(f"Книги '{name}' немає в наявності")

    def show_books(self):
        for book in self.books.values():
            print(book)


# Перевірка
lib = Library()
lib.add_book(Book("Kobzar", "Shevchenko", 5))
lib.add_book(Book("Kobzar", "Shevchenko", 2))
lib.user_take_book("Kobzar")
lib.show_books()