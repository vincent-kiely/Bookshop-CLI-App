# TODO: ADD comments to explain the functionality of the BookInventory Class

import csv
import random

class Book:
    def __init__(self, id, title, author, price, genres):
        self.id = id
        self.title = title
        self.author = author
        self.price = price
        self.genres = genres #list of genres

    def __repr__(self):
        return f"{self.id}: {self.title} by {self.author} - ${self.price:.2f} ({self.get_genre_str()})"

    def get_genre_str(self):
        return ", ".join(self.genres)

class BookInventory:
    def __init__(self):
        self.file_name = "book_inventory.csv"
        self.books = []

    def load_inventory(self):
        try:
            with open(self.file_name, mode="r", newline="") as file:
                reader = csv.DictReader(file)
                self.books = []
                for row in reader:
                    # Convert price to float and id to int
                    genres = []
                    for g in row["Genre(s)"].split(","):
                        cleaned = g.strip()
                        if cleaned:
                            genres.append(cleaned.title())
                    book = Book(
                        id=int(row["ID"]),
                        title=row["Title"],
                        author=row["Author"].title(),
                        price=float(row["Price"]),
                        genres=genres
                    )
                    self.books.append(book)
            print(f"Loaded {len(self.books)} books from {self.file_name}")
        except FileNotFoundError:
            print(f"No inventory file found ({self.file_name}). Starting with empty inventory.")

    def save_inventory(self):
        with open(self.file_name, mode="w", newline="") as file:
            fieldnames = ["ID", "Title", "Author", "Price", "Genre(s)"]
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()
            for book in self.books:
                genre_str = book.get_genre_str()
                writer.writerow({
                    "ID": book.id,
                    "Title": book.title,
                    "Author": book.author,
                    "Price": book.price,
                    "Genre(s)": genre_str
                })
        print(f"Saved {len(self.books)} books to {self.file_name}")

    def add_book(self, book):
        self.books.append(book)

    def remove_book(self, book_id):
        for b in self.books:
            if b.id == book_id:
                self.books.remove(b)
                break

    def list_books(self):
        return self.books

    def search_title(self, title):
        found = []
        for b in self.books:
            if title.strip().lower() in b.title.strip().lower():
                found.append(b)
        return found

    def search_author(self, name):
        found = []
        for b in self.books:
            if name.lower() in b.author.lower():
                found.append(b)
        return found

    def unique_genres(self):
        unique_genres = set()
        for b in self.books:
            for genre in b.genres:
                unique_genres.add(genre)
        return sorted(unique_genres)

    def unique_authors(self):
        unique_author = set()
        for b in self.books:
            unique_author.add(b.author)
        return sorted(unique_author)

    def generate_unique_id(self, min_id=1000, max_id=9999):
        existing_ids = self._existing_ids()

        if len(existing_ids) >= (max_id - min_id + 1):
            raise ValueError("No more unique IDs available")

        while True:
            new_id = random.randint(min_id, max_id)
            if new_id not in existing_ids:
                return new_id

    def _existing_ids(self):
        return {b.id for b in self.books}

    def check_book_in_inventory(self, book):
        for b in self.books:
            if book.title == b.title and book.author == b.author:
                return True
        return False