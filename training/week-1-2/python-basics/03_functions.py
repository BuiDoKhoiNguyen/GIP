"""
Demo functions trong Python.

Chạy file này bằng: python 03_functions.py
"""

from typing import Any


def greet(name: str) -> str:
    """Greet a person by name.

    Args:
        name: Tên người cần chào.

    Returns:
        Chuỗi chào mừng.
    """
    return f"Hello, {name}!"


def greet_with_default(name: str, greeting: str = "Hello") -> str:
    """Greet với default parameter.

    Args:
        name: Tên người cần chào.
        greeting: Lời chào (default: "Hello").

    Returns:
        Chuỗi chào mừng.
    """
    return f"{greeting}, {name}!"


def sum_all(*args: int) -> int:
    """Tính tổng tất cả arguments.

    Args:
        *args: Các số cần tính tổng.

    Returns:
        Tổng các số.
    """
    return sum(args)


def print_info(**kwargs: Any) -> None:
    """In thông tin từ keyword arguments.

    Args:
        **kwargs: Key-value pairs cần in.
    """
    for key, value in kwargs.items():
        print(f"  {key}: {value}")


def calculate_area(length: float, width: float) -> float:
    """Tính diện tích hình chữ nhật.

    Args:
        length: Chiều dài.
        width: Chiều rộng.

    Returns:
        Diện tích.

    Raises:
        ValueError: Nếu chiều dài hoặc chiều rộng âm.
    """
    if length < 0 or width < 0:
        raise ValueError("Dimensions must be positive")
    return length * width


def demo_basic_functions() -> None:
    """Demo các function cơ bản."""
    print("=" * 50)
    print("BASIC FUNCTIONS")
    print("=" * 50)

    # Simple function
    result = greet("Python")
    print(f"greet('Python') = '{result}'")

    # Default parameter
    result = greet_with_default("World")
    print(f"greet_with_default('World') = '{result}'")

    result = greet_with_default("World", "Hi")
    print(f"greet_with_default('World', 'Hi') = '{result}'")
    print()


def demo_args_kwargs() -> None:
    """Demo *args và **kwargs."""
    print("=" * 50)
    print("*ARGS & **KWARGS")
    print("=" * 50)

    # *args
    result = sum_all(1, 2, 3, 4, 5)
    print(f"sum_all(1, 2, 3, 4, 5) = {result}")

    # **kwargs
    print("\nprint_info(name='John', age=30):")
    print_info(name="John", age=30, city="Hanoi")
    print()


def demo_lambda() -> None:
    """Demo lambda functions."""
    print("=" * 50)
    print("LAMBDA FUNCTIONS")
    print("=" * 50)

    # Lambda
    square = lambda x: x**2
    print(f"square = lambda x: x ** 2")
    print(f"square(5) = {square(5)}")

    # Map
    numbers = [1, 2, 3, 4, 5]
    squared = list(map(lambda x: x**2, numbers))
    print(f"\nmap(lambda x: x**2, {numbers})")
    print(f"  = {squared}")

    # Filter
    evens = list(filter(lambda x: x % 2 == 0, numbers))
    print(f"\nfilter(lambda x: x % 2 == 0, {numbers})")
    print(f"  = {evens}")
    print()


def demo_exception_handling() -> None:
    """Demo exception handling."""
    print("=" * 50)
    print("EXCEPTION HANDLING")
    print("=" * 50)

    # Try-except
    print("Try divide by zero:")
    try:
        result = 10 / 0
    except ZeroDivisionError as e:
        print(f"  Caught ZeroDivisionError: {e}")

    # Custom exception
    print("\nTry calculate_area with negative:")
    try:
        area = calculate_area(-5, 10)
    except ValueError as e:
        print(f"  Caught ValueError: {e}")

    # Successful case
    print("\ncalculate_area(5, 10):")
    try:
        area = calculate_area(5, 10)
        print(f"  Area = {area}")
    except ValueError as e:
        print(f"  Error: {e}")
    print()


if __name__ == "__main__":
    demo_basic_functions()
    demo_args_kwargs()
    demo_lambda()
    demo_exception_handling()
