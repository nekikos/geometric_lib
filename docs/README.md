# Geometric lib

Библиотека для вычисления площади и периметра плоских фигур:
круга, квадрата, прямоугольника и треугольника.
С функциями `area` и `perimeter`.

## Функции

### circle.area(r)
Вычисляет площадь круга по радиусу.
```python
area(3)  # 28.27
```

### circle.perimeter(r)
Вычисляет длину окружности по радиусу.
```python
perimeter(3)  # 18.85
```

### square.area(a)
Вычисляет площадь квадрата по стороне.
```python
area(3)  # 9
```

### square.perimeter(a)
Вычисляет периметр квадрата по стороне.
```python
perimeter(3)  # 12
```

### rectangle.area(a, b)
Вычисляет площадь прямоугольника по двум сторонам.
```python
area(3, 5)  # 15
```

### rectangle.perimeter(a, b)
Вычисляет периметр прямоугольника по двум сторонам.
```python
perimeter(2, 5)  # 14
```

### triangle.area(a, h)
Вычисляет площадь треугольника по стороне и высоте, прилежащей к ней.
```python
area(3, 6)  # 9
```

### triangle.perimeter(a, b, c)
Вычисляет периметр треугольника по трём сторонам.
```python
perimeter(3, 5, 6)  # 14
```

## История изменений
- `8ba9aeb` — L-03: Circle and square added
- `d078c8d` — L-03: Docs added
- `4f636d7` — Add rectangle module
- `729335b` — Add triangle module
- `a3e5890` — fix rectnagle perimeter
- `bcd62f9` — Add docstrings to all functions
- `e0aedb6` — Add project documentation
- `228c29d` — Fix typos in docs
- `e950297` — Fix typos in docstrings
- `7a44f1f` — Update change history in docs
- `81bf57f` — Add unit tests for all figures
- Add testing info to docs

## Тесты
Unit-тесты на `unittest` лежат в файлах `test_circle.py`, `test_square.py`,
`test_rectangle.py`, `test_triangle.py`. Запуск всех тестов из корня проекта:
```
python -m unittest -v
```

## Формулы

### Площадь
- Circle: S = πR²
- Rectangle: S = ab
- Square: S = a²

### Периметр
- Circle: P = 2πR
- Rectangle: P = 2a + 2b
- Square: P = 4a
