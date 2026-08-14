import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pytest
import books
from books import BookCollection


@pytest.fixture(autouse=True)
def use_temp_data_file(tmp_path, monkeypatch):
    """Use a temporary data file for each test."""
    temp_file = tmp_path / "data.json"
    temp_file.write_text("[]")
    monkeypatch.setattr(books, "DATA_FILE", str(temp_file))


def test_add_book():
    collection = BookCollection()
    initial_count = len(collection.books)
    collection.add_book("1984", "George Orwell", 1949)
    assert len(collection.books) == initial_count + 1
    book = collection.find_book_by_title("1984")
    assert book is not None
    assert book.author == "George Orwell"
    assert book.year == 1949
    assert book.read is False

@pytest.mark.parametrize("title", ["", "   ", "\t\n"])
def test_add_book_rejects_empty_or_whitespace_title(title):
    collection = BookCollection()
    initial_count = len(collection.books)
    with pytest.raises(ValueError):
        collection.add_book(title, "George Orwell", 1949)
    assert len(collection.books) == initial_count

@pytest.mark.parametrize("title", [None, 123])
def test_add_book_rejects_non_string_title(title):
    collection = BookCollection()
    initial_count = len(collection.books)
    with pytest.raises(ValueError):
        collection.add_book(title, "George Orwell", 1949)
    assert len(collection.books) == initial_count

def test_add_book_accepts_valid_title():
    collection = BookCollection()
    initial_count = len(collection.books)
    book = collection.add_book("Animal Farm", "George Orwell", 1945)
    assert len(collection.books) == initial_count + 1
    assert book.title == "Animal Farm"
    found = collection.find_book_by_title("Animal Farm")
    assert found is not None
    assert found.author == "George Orwell"
    assert found.year == 1945

def test_mark_book_as_read():
    collection = BookCollection()
    collection.add_book("Dune", "Frank Herbert", 1965)
    result = collection.mark_as_read("Dune")
    assert result is True
    book = collection.find_book_by_title("Dune")
    assert book.read is True

def test_mark_book_as_read_invalid():
    collection = BookCollection()
    result = collection.mark_as_read("Nonexistent Book")
    assert result is False

def test_remove_book():
    collection = BookCollection()
    collection.add_book("The Hobbit", "J.R.R. Tolkien", 1937)
    result = collection.remove_book("The Hobbit")
    assert result is True
    book = collection.find_book_by_title("The Hobbit")
    assert book is None

def test_remove_book_invalid():
    collection = BookCollection()
    result = collection.remove_book("Nonexistent Book")
    assert result is False
