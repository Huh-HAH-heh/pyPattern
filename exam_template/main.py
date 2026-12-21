from exceptions import InsufficientValueError
from model import SampleModel


def main() -> None:
    model = SampleModel(name="Example", value=5)

    print(model)
    model.decrease(2)
    print(model)
    print(repr(model))

    try:
        model.decrease(10)
    except InsufficientValueError as error:
        print(f"Ожидаемая ошибка: {error}")


if __name__ == "__main__":
    main()
