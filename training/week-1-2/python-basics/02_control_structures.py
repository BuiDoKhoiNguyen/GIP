"""
Demo các cấu trúc điều khiển trong Python.

Chạy file này bằng: python 02_control_structures.py
"""


def demo_if_else() -> None:
    """Demo if-elif-else."""
    print("=" * 50)
    print("IF-ELIF-ELSE")
    print("=" * 50)

    age: int = 20

    print(f"age = {age}")
    print("Kiểm tra độ tuổi:")

    if age < 18:
        status = "Minor"
    elif age < 65:
        status = "Adult"
    else:
        status = "Senior"

    print(f"  Status: {status}")

    # Ternary operator
    status_ternary = "Adult" if age >= 18 else "Minor"
    print(f"  Ternary: {status_ternary}")
    print()


def demo_for_loop() -> None:
    """Demo for loop."""
    print("=" * 50)
    print("FOR LOOP")
    print("=" * 50)

    # Loop qua list
    fruits = ["apple", "banana", "cherry"]
    print("Loop qua list:")
    for fruit in fruits:
        print(f"  - {fruit}")

    # Range
    print("\nLoop với range(5):")
    for i in range(5):
        print(f"  i = {i}")

    # Enumerate
    print("\nLoop với enumerate:")
    for index, fruit in enumerate(fruits):
        print(f"  {index}: {fruit}")

    # Loop qua dict
    person = {"name": "John", "age": 30, "city": "Hanoi"}
    print("\nLoop qua dictionary:")
    for key, value in person.items():
        print(f"  {key}: {value}")
    print()


def demo_while_loop() -> None:
    """Demo while loop."""
    print("=" * 50)
    print("WHILE LOOP")
    print("=" * 50)

    count = 0
    print("While count < 5:")
    while count < 5:
        print(f"  count = {count}")
        count += 1

    print()


def demo_break_continue() -> None:
    """Demo break và continue."""
    print("=" * 50)
    print("BREAK & CONTINUE")
    print("=" * 50)

    print("Loop từ 0-9, skip 3, dừng tại 7:")
    for i in range(10):
        if i == 3:
            print(f"  {i} (skipped)")
            continue
        if i == 7:
            print(f"  Stopped at {i}")
            break
        print(f"  {i}")
    print()


def demo_list_comprehension() -> None:
    """Demo list comprehension."""
    print("=" * 50)
    print("LIST COMPREHENSION")
    print("=" * 50)

    # Basic
    squares = [x**2 for x in range(5)]
    print(f"[x**2 for x in range(5)] = {squares}")

    # With condition
    evens = [x for x in range(10) if x % 2 == 0]
    print(f"[x for x in range(10) if x % 2 == 0] = {evens}")

    # Dict comprehension
    squares_dict = {x: x**2 for x in range(5)}
    print(f"{{x: x**2 for x in range(5)}} = {squares_dict}")
    print()


if __name__ == "__main__":
    demo_if_else()
    demo_for_loop()
    demo_while_loop()
    demo_break_continue()
    demo_list_comprehension()
