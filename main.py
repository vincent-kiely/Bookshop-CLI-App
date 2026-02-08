# TODO: ADD comments to explain the functionality of the application

from books import BookInventory
from shop_functions import Cart
import input_helpers

def menu():
    while True:
        print("\n--- Bookshop Menu ---")
        print("1. List all books")
        print("2. Search by title")
        print("3. Search by author")
        print("4. Show unique genres")
        print("5. Show unique authors")
        print("6. Add book to cart")
        print("7. View cart")
        print("8. View cart total")
        print("9. Add new book to inventory")
        print("10. Remove book from inventory")
        print("11. Exit")

        choice = input("Choose an option: ")

        match choice:
            case "1":
                for book in inventory.list_books():
                    print(book)

            case "2":
                input_helpers.search_title(inventory)

            case "3":
                input_helpers.search_author(inventory)

            case "4":
                print("\nGenres:")
                for genre in inventory.unique_genres():
                    print(f"- {genre}")

            case "5":
                print("\nAuthor:")
                for author in inventory.unique_authors():
                    print(f"- {author}")

            case "6":
                book_id = input_helpers.get_valid_book_id("\nEnter book ID to add to cart: ", inventory)
                quantity = input_helpers.get_valid_quantity("Enter quantity: ")
                cart.add_item(inventory, book_id, quantity)

            case "7":
                cart.print_cart()

            case "8":
                print(f"Cart total: ${cart.total_price():.2f}")

            case "9":
                # Add new book
                new_book = input_helpers.create_book_from_input(inventory)

                if inventory.check_book_in_inventory(new_book):
                    print(f"\nBook '{new_book.title}' by '{new_book.author}' already exists in inventory.")
                else:
                    inventory.add_book(new_book)
                    print(f"\n'{new_book.title}' has been added to inventory.")

                    # Save inventory after modification
                    inventory.save_inventory()

            case "10":
                # Remove book
                book_id = int(input("\nEnter book ID to remove: "))
                inventory.remove_book(book_id)
                print(f"\nBook with ID {book_id} removed from inventory.")

                # Save inventory after modification
                inventory.save_inventory()

            case "11":
                # Save inventory on exit
                inventory.save_inventory()
                print("\nExiting Bookshop. Goodbye!")
                break

            case _:
                print("\nInvalid choice, try again.")

if __name__ == "__main__":
    # Initialize inventory and load CSV
    inventory = BookInventory()
    inventory.load_inventory()

    # Initialize Cart
    cart = Cart()

    try:
        menu()
    except KeyboardInterrupt:
        # Save inventory on exit
        inventory.save_inventory()
        print("\nExiting Bookshop. Goodbye!")
