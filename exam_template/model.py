from exceptions import InsufficientValueError


class SampleModel:
    """Нейтральная модель с именем и неотрицательным целочисленным значением."""

    def __init__(self, name: str, value: int) -> None:
        if not isinstance(name, str):
            raise TypeError("Имя должно быть строкой")
        if not name.strip():
            raise ValueError("Имя не может быть пустым")

        if not isinstance(value, int) or isinstance(value, bool):
            raise TypeError("Значение должно быть целым числом")
        if value < 0:
            raise ValueError("Значение не может быть отрицательным")

        self._name = name.strip()
        self._value = value

    @property
    def name(self) -> str:
        """Возвращает имя модели."""
        return self._name

    @property
    def value(self) -> int:
        """Возвращает текущее значение."""
        return self._value

    def decrease(self, amount: int = 1) -> None:
        """Уменьшает значение на amount, если операция допустима."""
        if not isinstance(amount, int) or isinstance(amount, bool):
            raise TypeError("Размер операции должен быть целым числом")
        if amount <= 0:
            raise ValueError("Размер операции должен быть больше нуля")
        if amount > self._value:
            raise InsufficientValueError(
                f"Недостаточно значения: доступно {self._value}, запрошено {amount}"
            )

        self._value -= amount

    def __str__(self) -> str:
        """Возвращает удобное для пользователя представление."""
        return f"{self._name}: {self._value}"

    def __repr__(self) -> str:
        """Возвращает представление, полезное при отладке."""
        return f"SampleModel(name={self._name!r}, value={self._value!r})"
