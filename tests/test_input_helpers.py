import pytest
from book import Book
from book_inventory import BookInventory
import input_helpers

# Fixtures for setup
@pytest.fixture
def inventory():
    inventory = BookInventory()
    inventory.books = [
        Book(1, "Test Book 1", "Test Author 1", 10.0, ["Action"]),
        Book(2, "Test Book 2", "Test Author 2", 15.0, ["Action", "Romance"])
    ]
    return inventory

def test_get_non_empty_input(monkeypatch):
    # Provides three inputs to the function
    # The first two empty inputs will fail gracefully then return the final input
    inputs = iter(["", " ", "test input"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))
    result = input_helpers.get_non_empty_input("Enter Test Input: ")
    assert result == "test input"

def test_get_valid_price(monkeypatch):
    # Provides four inputs to the function
    inputs = iter(["test", "-5", "0", "10.5"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))
    result = input_helpers.get_valid_price("Enter Test Input: ")
    assert result == 10.5
    
def test_get_genres(monkeypatch):
    inputs = iter(["", " , ", "Fantasy, Fantasy, Sci-Fi"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))
    genres = input_helpers.get_genres("Enter genres: ")
    assert genres == ["Fantasy", "Sci-Fi"]
