class InsufficientValueError(Exception):
    """Ошибка при попытке выполнить операцию без достаточного значения."""

    def __init__(self, message: str) -> None:
        super().__init__(message)
