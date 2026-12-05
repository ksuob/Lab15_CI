def add_numbers(a, b):
    """Возвращает сумму двух чисел."""
    return a + b


def divide_numbers(a, b):
    """Делит первое число на второе."""
    if b == 0:
        raise ValueError("Деление на ноль невозможно")
    return a / b


if __name__ == "__main__":
    print(add_numbers(5, 3))
    print(divide_numbers(10, 2))
