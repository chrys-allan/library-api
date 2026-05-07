import pytest
from pydantic import ValidationError
from schemas.books import BookCreate

def test_year_zero_raises_error():
    """Year cannot be lower than 1000"""
    with pytest.raises(ValidationError):
        BookCreate(
            title="Test Book",
            author="Author",
            year=0,
            isbn="1234567890"
        )

def test_year_too_far_in_future_raises_error():
    """Year shouldn't be far beyond current year"""
    with pytest.raises(ValidationError):
        BookCreate(
            title="Test Book",
            author="Author",
            year=9999,
            isbn="1234567890"
        )

def test_year_negative_raises_error():
    """Negative year is invalid"""
    with pytest.raises(ValidationError):
        BookCreate(
            title="Test Book",
            author="Author",
            year=-100,
            isbn="1234567890"
        )

def test_isbn_too_short_raises_error():
    """ISBN lower than 10 chars is invalid"""
    with pytest.raises(ValidationError):
        BookCreate(
            title="Test Book",
            author="Author",
            year=2020,
            isbn="123"
        )

def test_isbn_too_long_raises_error():
    """ISBN longer than 13 chars is invalid"""
    with pytest.raises(ValidationError):
        BookCreate(
            title="Test Book",
            author="Author",
            year=2020,
            isbn="12345678901234"
        )

def test_title_only_spaces_raises_error():
    """Title only with spaces is invalid"""
    with pytest.raises(ValidationError):
        BookCreate(
            title="     ",
            author="Author",
            year=2020,
            isbn="1234567890"
        )

def test_title_empty_string_raises_error():
    """Empty title is invalid"""
    with pytest.raises(ValidationError):
        BookCreate(
            title="",
            author="Author",
            year=2020,
            isbn="1234567890"
        )

def test_title_with_trailing_spaces_is_stripped():
    """Title with spaces at edges should be stripped"""
    book = BookCreate(
        title="    Valid Title    ",
        author="Author",
        year=2020,
        isbn="1234567890"
    )
    assert book.title == "Valid Title"

def test_valid_data_passes():
    """Book with all valid values"""
    book = BookCreate(
            title="Valid Book",
            author="Author",
            year=2020,
            isbn="1234567890"
        )
    assert book.title == "Valid Book"
    assert book.author == "Author"
    assert book.year == 2020
    assert book.isbn == "1234567890"
