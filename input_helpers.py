# TODO: ADD comments to explain how the input_helpers file is used to handle input

from book import Book

def search_author(inventory):
    author = get_non_empty_input("\nEnter Author Name: ")
    search_result = inventory.search_author(author)

    if search_result:
        print(f"\nBook(s) written by '{author.strip()}':")
        for result in search_result:
            print(result)
    else:
        print(f"No books found written by '{author.strip()}' in Bookshop Inventory.")

def search_title(inventory):
    title = get_non_empty_input("\nEnter book title: ")
    search_result = inventory.search_title(title)

    if search_result:
        print(f"\nBook(s) containing '{title.strip()}' available in Bookshop Inventory:")
        for result in search_result:
            print(result)
    else:
        print(f"Book '{title.strip()}' not available in Bookshop Inventory.")

def create_book_from_input(inventory):
    title = get_non_empty_input("\nEnter book title: ")
    author = get_non_empty_input("Enter author: ")
    price = get_valid_price("Enter price: ")
    genre = get_genres("Enter genre(s) (comma-separated, e.g. Fantasy, Adventure): ")

    new_id = inventory.generate_unique_id()
    return Book(new_id, title, author, price, genre)

def get_valid_book_id(prompt, inventory):
    while True:
        try:
            book_id = int(input(prompt))
            for book in inventory.list_books():
                if book_id == book.id:
                    return book_id
            print("Book ID not found in inventory.")
        except ValueError:
            print("Invalid input. Please enter a number.")

def get_valid_quantity(prompt):
    while True:
        try:
            qty = int(input(prompt))
            if qty > 0:
                return qty
            print("Quantity must be greater than 0.")
        except ValueError:
            print("Invalid input. Please enter a whole number.")

def get_non_empty_input(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Input cannot be empty. Please try again.")

def get_valid_price(prompt):
    while True:
        try:
            price = float(input(prompt))
            if price > 0:
                return price
            print("Price must be greater than 0.")
        except ValueError:
            print("Invalid price. Please enter a number.")

def get_genres(prompt):
    while True:
        raw_input = input(prompt).strip()
        if not raw_input:
            print("Genre cannot be empty.")
            continue

        seen = set()
        genres = []

        for genre in raw_input.split(","):
            cleaned = genre.strip().title()
            if cleaned and cleaned not in seen:
                genres.append(cleaned)
                seen.add(cleaned)

        if genres:
            return genres  # returns a list
        print("Please enter at least one valid genre.")