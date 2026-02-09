import pytest
from book import Book
from book_inventory import BookInventory

# Fixture for setup
@pytest.fixture
def inventory():
    inventory = BookInventory()
    inventory.books = [
        Book(1, "Test Book 1", "Test Author 1", 10.0, ["Action"]),
        Book(2, "Test Book 2", "Test Author 2", 15.0, ["Action", "Romance"])
    ]
    return inventory

def test_add_book(inventory):
    new_book = Book(3, "Test Book 3", "Test Author 3", 12.0, ["Horror", "Romance"])
    inventory.add_book(new_book)
    assert new_book in inventory.list_books()

def test_remove_book(inventory):
    inventory.remove_book(1)
    ids = []
    for b in inventory.list_books():
        ids.append(b.id)
    assert 1 not in ids


def test_remove_nonexistent_book(inventory):
    # Remove a book ID that doesn't exist
    inventory.remove_book(999)
    # The existing books should remain unchanged
    ids = []
    for b in inventory.list_books():
        ids.append(b.id)
    assert 1 in ids
    assert 2 in ids
    assert 999 not in ids

def test_search_title(inventory):
    results = inventory.search_title("test book 1")
    assert len(results) == 1
    assert results[0].title == "Test Book 1"

def test_search_title_not_found(inventory):
    # Search for a title that does not exist
    results = inventory.search_title("Failing Test Book")
    assert results == []

def test_search_author(inventory):
    results = inventory.search_author("test author 1")
    assert len(results) == 1
    assert results[0].author == "Test Author 1"

def test_search_author_not_found(inventory):
    # Search for a author that does not exist
    results = inventory.search_author("Failing Test Author")
    assert results == []