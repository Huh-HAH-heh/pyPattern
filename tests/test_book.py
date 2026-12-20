import pytest
from book import Book
from exceptions import NoAvailableCopiesError


def test_lend_copy_decreases_count(available_book: Book) -> None:
    """Проверяет уменьшение количества копий с использованием фикстуры."""
    available_book.lend_copy()
    assert available_book.copies == 2


def test_lend_copy_raises_when_empty(empty_book: Book) -> None:
    """Проверяет выброс исключения NoAvailableCopiesError при нулевом остатке."""
    with pytest.raises(NoAvailableCopiesError, match="нет доступных копий"):
        empty_book.lend_copy()


@pytest.mark.parametrize(
    "initial_copies, expected_copies",
    [
        (1, 0),   # граничный случай: забрали последнюю копию
        (3, 2),   # обычный случай
        (10, 9),  # большое количество копий
    ],
)
def test_lend_copy_parametrized(initial_copies: int, expected_copies: int) -> None:
    """Проверяет метод lend_copy на разных начальных значениях копий."""
    book = Book(title="Тестовая книга", copies=initial_copies)
    book.lend_copy()
    assert book.copies == expected_copies


@pytest.mark.parametrize(
    "invalid_title, invalid_copies",
    [
        ("", 5),        # пустое название
        ("   ", 2),     # название из одних пробелов
        ("Дюна", -1),   # отрицательное количество копий
    ],
)
def test_book_init_validation(invalid_title: str, invalid_copies: int) -> None:
    """Проверяет выброс ValueError при передаче некорректных данных в конструктор."""
    with pytest.raises(ValueError):
        Book(title=invalid_title, copies=invalid_copies)
