class Library:
    books_available = 100    # Total books in library

    def __init__(self, name: str, book: str):
        self.name = name         # Instance attribute
        self.book = book

    # TODO: Implement class methods to manage book lending
    # TODO: Implement return_books method to increase the number of books available

    @classmethod
    def lend_books(cls, a_books: int) -> None:
        cls.books_available -= a_books
    
    @classmethod
    def return_books(cls, r_books: int) -> None:
        cls.books_available += r_books



# Don't change the code below
print(f"Initial status: {Library.books_available} books available")
Library.lend_books(30)
print(f"After lending: {Library.books_available} books available")
Library.return_books(10)
print(f"After return: {Library.books_available} books available")
