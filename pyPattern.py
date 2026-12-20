
# main.py
from book import Book
from exceptions import NoAvailableCopiesError

def main() -> None:
    book1 = Book("dune",2)
    book2 = Book("1984",0)
    print("состояние начальное")
    print(book1)
    print(book2)
    print("проверка работы метода lend_copy()")
    book1.lend_copy()
    print(book1)  # останется 1 копияЭ

    print("\nПробуем выдать '1984', где 0 копий:")
    try:
        book2.lend_copy()
    except NoAvailableCopiesError as e:
        print(f"Ожидаемо перехватили ошибку: {e}")


if __name__ == "__main__":
    main()