# q4.py

class Book:
    def __init__(self, title: str, author: str, year: int):
        self.title = title
        self.author = author
        self.year = year

    def __str__(self):
        return f'"{self.title}" by {self.author} ({self.year})'

    def __eq__(self, other):
        if not isinstance(other, Book):
            return False
        return self.title == other.title and self.author == other.author

    def age(self, current_year: int) -> int:
        return current_year - self.year


class EBook(Book):
    def __init__(self, title: str, author: str, year: int, size_mb: float):
        super().__init__(title, author, year)
        self.size_mb = size_mb

    def __str__(self):
        return f'"{self.title}" by {self.author} ({self.year}) [{self.size_mb}MB]'

    def download_seconds(self, mbit_per_s: float) -> float:
        # 1 MB = 8 Mbits
        total_mbits = self.size_mb * 8
        seconds = total_mbits / mbit_per_s
        return round(seconds, 1)


class Library:
    def __init__(self):
        self.books = []

    def add(self, book: Book):
        # Ignore if an equal book is already present
        if book not in self.books:
            self.books.append(book)

    def find_by_author(self, author: str) -> list:
        return [b for b in self.books if b.author == author]

    def oldest(self) -> Book:
        if not self.books:
            return None
        return min(self.books, key=lambda b: b.year)

    def __len__(self):
        return len(self.books)


# --- Demo Block ---
if __name__ == "__main__":
    # Create 3 Books
    b1 = Book("1984", "George Orwell", 1949)
    b2 = Book("Brave New World", "Aldous Huxley", 1932)
    b3 = Book("Animal Farm", "George Orwell", 1945)

    # Create 2 EBooks
    eb1 = EBook("Python Crash Course", "Eric Matthes", 2019, 15.5)
    eb2 = EBook("Clean Code", "Robert C. Martin", 2008, 8.2)

    # Initialize Library
    lib = Library()

    # Add books
    lib.add(b1)
    lib.add(b2)
    lib.add(b3)
    lib.add(eb1)
    lib.add(eb2)

    # Attempt duplicate addition
    b1_duplicate = Book("1984", "George Orwell", 1949)
    lib.add(b1_duplicate)

    # Demonstrate outputs and methods
    print(f"Total books in library (expected 5): {len(lib)}")
    print("Book __str__:", str(b1))
    print("EBook __str__:", str(eb1))
    print("Book Age (in 2026):", b1.age(2026))
    print("EBook Download Time at 50 Mbit/s:", eb1.download_seconds(50))

    print("\nBooks by George Orwell:")
    for book in lib.find_by_author("George Orwell"):
        print("  -", book)

    print("\nOldest Book in Library:", lib.oldest())