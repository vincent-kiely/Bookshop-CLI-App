import pytest
from cart import Cart
from book import Book
from book_inventory import BookInventory

# Fixtures for setup
@pytest.fixture
def inventory():
    inventory = BookInventory()
    inventory.books = [
        Book(1, "Test Book 1", "Test Author 1", 10.0, ["Action"]),
        Book(2, "Test Book 2", "Test Author 2", 15.0, ["Action", "Romance"])
    ]
    return inventory

@pytest.fixture
def cart():
    return Cart()

def test_add_item_quantity(inventory, cart):
    cart.add_item(inventory, 1, 3)
    assert cart.cart_items[1]["quantity"] == 3

def test_add_nonexistent_book(cart, inventory):
    # Try to add a book that doesn't exist
    cart.add_item(inventory, 999, 1)
    # Cart should remain empty
    assert cart.cart_items == {}

def test_remove_nonexistent_book(cart):
    # Cart is empty
    cart.remove_item(5)  # remove book ID that is not in cart
    # Cart remains empty, no crash
    assert cart.cart_items == {}

def test_total_price(inventory, cart):
    cart.add_item(inventory, 1, 2)
    cart.add_item(inventory, 2, 1)
    assert cart.total_price() == (10.0 * 2 + 15.0 * 1)

def test_total_price_empty_cart(cart):
    # Total price of empty cart should be 0
    assert cart.total_price() == 0

def test_total_price_after_invalid_add(cart, inventory):
    # Add a valid book
    cart.add_item(inventory, 1, 2)
    # Add non-existent book
    cart.add_item(inventory, 999, 3)
    # Total price only counts the valid book
    assert cart.total_price() == 20.0