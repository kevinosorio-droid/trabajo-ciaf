import math

from suma import sumar


def test_sumar():
    assert math.isclose(sumar(0.1, 0.2), 0.3)