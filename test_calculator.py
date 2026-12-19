import pytest
from calculator import Calculator


@pytest.fixture
def calc():
    return Calculator()


def test_add(calc):
    assert calc.add(2, 3) == 5


def test_subtract(calc):
    assert calc.subtract(5, 3) == 2


def test_multiply(calc):
    assert calc.multiply(3, 3) == 9


def test_divide(calc):
    assert calc.divide(10, 2) == 5


def test_divide_by_zero(calc):
    with pytest.raises(ValueError):
        calc.divide(5, 0)


@pytest.mark.parametrize(
    "a, b, expected",
    [
        (2, 3, 5),
        (-5, 5, 0),
        (0, 0, 0),
        (1.5, 2.5, 4),
    ],
)
def test_add_parametrize(calc, a, b, expected):
    assert calc.add(a, b) == expected


@pytest.mark.parametrize(
    "a, b, expected",
    [
        (10, 2, 5),
        (7.5, 2.5, 3),
        (1, 4, 0.25),
        (-8, 2, -4),
    ],
)
def test_divide_parametrize(calc, a, b, expected):
    assert calc.divide(a, b) == expected
