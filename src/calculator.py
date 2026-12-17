def add(a, b):
    """Сложение двух чисел."""
    return a + b


def subtract(a, b):
    """Вычитание двух чисел."""
    return a - b


def multiply(a, b):
    """Умножение двух чисел."""
    return a * b


def divide(a, b):
    """Деление двух чисел с проверкой деления на ноль."""
    if b == 0:
        raise ZeroDivisionError("Деление на ноль невозможно")
    return a / b
