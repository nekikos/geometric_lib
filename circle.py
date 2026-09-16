import math


def area(r):
    """Вычисляет площадь круга по радиусу.

    Пример вызова: area(3) -> 28.27
    """
    return math.pi * r * r


def perimeter(r):
    """Вычесляет периметр круга по радиусу.

    Пример вызова: perimeter(3) -> 18.84
    """
    return 2 * math.pi * r
