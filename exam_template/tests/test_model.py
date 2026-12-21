import pytest

from exceptions import InsufficientValueError
from model import SampleModel


def test_decrease_changes_value(normal_model: SampleModel) -> None:
    normal_model.decrease()
    assert normal_model.value == 4


def test_decrease_raises_when_value_is_insufficient(
    empty_model: SampleModel,
) -> None:
    with pytest.raises(InsufficientValueError, match="Недостаточно значения"):
        empty_model.decrease()


@pytest.mark.parametrize(
    "initial_value, amount, expected_value",
    [
        (1, 1, 0),   # граничный случай: значение становится нулевым
        (5, 2, 3),   # обычный случай
        (10, 4, 6),  # другое допустимое значение
    ],
)
def test_decrease_parametrized(
    initial_value: int,
    amount: int,
    expected_value: int,
) -> None:
    model = SampleModel(name="Test", value=initial_value)

    model.decrease(amount)

    assert model.value == expected_value


@pytest.mark.parametrize(
    "name, value, expected_error",
    [
        ("", 5, ValueError),
        ("   ", 5, ValueError),
        ("Example", -1, ValueError),
        ("Example", 1.5, TypeError),
        ("Example", True, TypeError),
        (123, 5, TypeError),
    ],
)
def test_constructor_validation(
    name: object,
    value: object,
    expected_error: type[Exception],
) -> None:
    with pytest.raises(expected_error):
        SampleModel(name, value)
