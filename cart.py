# TODO: ADD comments to explain the functionality of the Cart Class

class Cart:
    def __init__(self):
        self.cart_items = {}

    def add_item(self, inventory, book_id, quantity):
        for book in inventory.list_books():
            if book.id == book_id:
                if book_id in self.cart_items:
                    self.cart_items[book_id].quantity += quantity
                else:
                    self.cart_items[book_id] = {
                        "book": book,
                        "quantity": quantity
                    }
                print(f"Added {quantity} '{book.title}' to cart")
                return

        print("Book not found")

    def remove_item(self, book_id):
        if book_id in self.cart_items:
            del self.cart_items[book_id]
            print("\nItem removed from cart")
        else:
            print("\nItem not found in cart")

    def print_cart(self):
        if not self.cart_items:
            print("\nNo items added to cart")
            return

        print(f"\nTotal items: {len(self.cart_items)}")
        for item in self.cart_items.values():
            book = item["book"]
            quantity = item["quantity"]
            total = book.price * quantity
            print(f"{book.title} x{quantity} - {total:.2f}")

    def total_price(self):
        total_price = 0
        for item in self.cart_items.values():
            total_price += item["book"].price * item["quantity"]
        return total_price