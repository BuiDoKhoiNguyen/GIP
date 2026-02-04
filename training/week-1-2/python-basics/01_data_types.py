"""
Demo các kiểu dữ liệu cơ bản trong Python.

Chạy file này bằng: python 01_data_types.py
"""


def demo_numbers() -> None:
    """Demo số nguyên và số thực."""
    print("=" * 50)
    print("NUMBERS (Số)")
    print("=" * 50)

    # Integer
    age: int = 25
    count: int = -10
    print(f"age = {age} (type: {type(age).__name__})")
    print(f"count = {count}")

    # Float
    price: float = 19.99
    pi: float = 3.14159
    print(f"price = {price} (type: {type(price).__name__})")
    print(f"pi = {pi}")

    # Operations
    print("\nPhép toán:")
    print(f"10 + 5 = {10 + 5}")
    print(f"10 - 5 = {10 - 5}")
    print(f"10 * 5 = {10 * 5}")
    print(f"10 / 3 = {10 / 3:.4f}")
    print(f"10 // 3 = {10 // 3} (chia lấy phần nguyên)")
    print(f"10 % 3 = {10 % 3} (chia lấy dư)")
    print(f"2 ** 3 = {2 ** 3} (lũy thừa)")
    print()


def demo_strings() -> None:
    """Demo chuỗi ký tự."""
    print("=" * 50)
    print("STRINGS (Chuỗi)")
    print("=" * 50)

    name: str = "Python"
    message: str = "Hello World"

    print(f"name = '{name}' (type: {type(name).__name__})")
    print(f"message = '{message}'")

    # String formatting
    print("\nf-string formatting:")
    greeting = f"Hello {name}!"
    print(f"greeting = '{greeting}'")

    # Common methods
    text = "hello world"
    print(f"\nString methods trên '{text}':")
    print(f"  .upper() = '{text.upper()}'")
    print(f"  .title() = '{text.title()}'")
    print(f"  .split(' ') = {text.split(' ')}")
    print(f"  len() = {len(text)}")
    print()


def demo_lists() -> None:
    """Demo danh sách."""
    print("=" * 50)
    print("LISTS (Danh sách)")
    print("=" * 50)

    fruits: list[str] = ["apple", "banana", "cherry"]
    numbers: list[int] = [1, 2, 3, 4, 5]

    print(f"fruits = {fruits}")
    print(f"numbers = {numbers}")

    # Indexing
    print(f"\nIndexing:")
    print(f"  fruits[0] = '{fruits[0]}'")
    print(f"  fruits[-1] = '{fruits[-1]}' (phần tử cuối)")

    # Slicing
    print(f"\nSlicing:")
    print(f"  numbers[1:4] = {numbers[1:4]}")
    print(f"  numbers[:3] = {numbers[:3]}")
    print(f"  numbers[2:] = {numbers[2:]}")

    # Operations
    print(f"\nOperations:")
    fruits.append("orange")
    print(f"  Sau append('orange'): {fruits}")
    fruits.pop()
    print(f"  Sau pop(): {fruits}")
    print()


def demo_dicts() -> None:
    """Demo từ điển."""
    print("=" * 50)
    print("DICTIONARIES (Từ điển)")
    print("=" * 50)

    person: dict[str, str | int] = {"name": "John", "age": 30, "city": "Hanoi"}

    print(f"person = {person}")
    print(f"person['name'] = '{person['name']}'")
    print(f"person.get('age') = {person.get('age')}")
    print(f"person.get('job', 'N/A') = '{person.get('job', 'N/A')}'")

    print(f"\nKeys: {list(person.keys())}")
    print(f"Values: {list(person.values())}")
    print()


def demo_sets() -> None:
    """Demo tập hợp."""
    print("=" * 50)
    print("SETS (Tập hợp)")
    print("=" * 50)

    unique_numbers: set[int] = {1, 2, 3, 3, 4}
    print(f"{{1, 2, 3, 3, 4}} = {unique_numbers} (tự động loại bỏ trùng)")

    a: set[int] = {1, 2, 3}
    b: set[int] = {2, 3, 4}
    print(f"\na = {a}")
    print(f"b = {b}")
    print(f"a | b (union) = {a | b}")
    print(f"a & b (intersection) = {a & b}")
    print(f"a - b (difference) = {a - b}")
    print()


def demo_booleans() -> None:
    """Demo boolean."""
    print("=" * 50)
    print("BOOLEANS")
    print("=" * 50)

    is_active: bool = True
    is_admin: bool = False

    print(f"is_active = {is_active}")
    print(f"is_admin = {is_admin}")

    print("\nComparisons:")
    print(f"10 > 5 = {10 > 5}")
    print(f"10 == 10 = {10 == 10}")
    print(f"10 != 5 = {10 != 5}")

    print("\nLogic:")
    print(f"True and False = {True and False}")
    print(f"True or False = {True or False}")
    print(f"not True = {not True}")
    print()


if __name__ == "__main__":
    demo_numbers()
    demo_strings()
    demo_lists()
    demo_dicts()
    demo_sets()
    demo_booleans()
