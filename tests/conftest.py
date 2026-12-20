


import pytest
from book import Book


@pytest.fixture
def available_book() -> Book:
    """Возвращает книгу с доступными копиями для тестов."""
    return Book(title="Дюна",  copies=3)


@pytest.fixture
def empty_book() -> Book:
    """Возвращает книгу без доступных копий."""
    return Book(title="1984",  copies=0)
