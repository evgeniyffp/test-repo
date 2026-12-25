from math_utils import add, multiply


def test_add_positive_integers():
    assert add(2, 3) == 5


def test_add_negative_numbers():
    assert add(-1, -1) == -2


def test_add_zero():
    assert add(0, 5) == 5


def test_add_floats():
    assert add(1.5, 2.5) == 4.0


def test_multiply_positive_integers():
    assert multiply(2, 3) == 6


def test_multiply_negative_numbers():
    assert multiply(-1, -1) == 1


def test_multiply_zero():
    assert multiply(0, 5) == 0


def test_multiply_floats():
    assert multiply(1.5, 2.5) == 3.75
