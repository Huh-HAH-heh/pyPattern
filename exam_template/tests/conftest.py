import pytest

from model import SampleModel


@pytest.fixture
def normal_model() -> SampleModel:
    """Модель для обычного успешного сценария."""
    return SampleModel(name="Normal", value=5)


@pytest.fixture
def empty_model() -> SampleModel:
    """Модель для проверки граничного случая с нулевым значением."""
    return SampleModel(name="Empty", value=0)
