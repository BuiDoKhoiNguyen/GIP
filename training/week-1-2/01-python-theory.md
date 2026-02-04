# Python Cơ Bản - Lý Thuyết

## 1. Giới thiệu Python

Python là ngôn ngữ lập trình:

- **Đơn giản, dễ đọc**: Cú pháp gần với tiếng Anh
- **Đa năng**: Web, AI/ML, Data Science, Automation
- **Cộng đồng lớn**: Nhiều thư viện hỗ trợ

## 2. Cài đặt Python

```bash
# Kiểm tra phiên bản Python
python --version  # hoặc python3 --version

# Nên dùng Python 3.12+
```

## 3. Kiểu dữ liệu cơ bản

### Numbers (Số)

```python
# Integer (số nguyên)
age = 25
count = -10

# Float (số thực)
price = 19.99
pi = 3.14159

# Phép toán
result = 10 + 5   # 15
result = 10 - 5   # 5
result = 10 * 5   # 50
result = 10 / 3   # 3.333...
result = 10 // 3  # 3 (chia lấy phần nguyên)
result = 10 % 3   # 1 (chia lấy dư)
result = 2 ** 3   # 8 (lũy thừa)
```

### Strings (Chuỗi)

```python
name = "Python"
message = 'Hello World'
multiline = """
Đây là chuỗi
nhiều dòng
"""

# Nối chuỗi
greeting = "Hello " + name  # "Hello Python"

# f-string (Python 3.6+)
greeting = f"Hello {name}"  # "Hello Python"

# Một số methods phổ biến
text = "hello world"
text.upper()      # "HELLO WORLD"
text.lower()      # "hello world"
text.title()      # "Hello World"
text.strip()      # Xóa khoảng trắng đầu/cuối
text.split(" ")   # ["hello", "world"]
len(text)         # 11
```

### Lists (Danh sách)

```python
# Danh sách có thể thay đổi (mutable)
fruits = ["apple", "banana", "cherry"]
numbers = [1, 2, 3, 4, 5]
mixed = [1, "hello", 3.14, True]

# Truy cập phần tử
fruits[0]   # "apple"
fruits[-1]  # "cherry" (phần tử cuối)

# Thao tác
fruits.append("orange")    # Thêm cuối
fruits.insert(0, "mango")  # Thêm vị trí 0
fruits.remove("banana")    # Xóa theo giá trị
fruits.pop()               # Xóa và trả về phần tử cuối
len(fruits)                # Độ dài

# Slicing
numbers[1:4]   # [2, 3, 4]
numbers[:3]    # [1, 2, 3]
numbers[2:]    # [3, 4, 5]
```

### Tuples (Bộ giá trị)

```python
# Không thể thay đổi (immutable)
coordinates = (10, 20)
colors = ("red", "green", "blue")

x, y = coordinates  # Unpacking: x=10, y=20
```

### Dictionaries (Từ điển)

```python
# Key-value pairs
person = {
    "name": "John",
    "age": 30,
    "city": "Hanoi"
}

# Truy cập
person["name"]       # "John"
person.get("age")    # 30
person.get("job", "N/A")  # "N/A" (default)

# Thao tác
person["email"] = "john@example.com"  # Thêm/Sửa
del person["city"]                    # Xóa
person.keys()                         # dict_keys
person.values()                       # dict_values
person.items()                        # dict_items
```

### Sets (Tập hợp)

```python
# Không trùng lặp, không thứ tự
unique_numbers = {1, 2, 3, 3, 4}  # {1, 2, 3, 4}

unique_numbers.add(5)
unique_numbers.remove(1)

# Phép toán tập hợp
a = {1, 2, 3}
b = {2, 3, 4}
a | b  # Union: {1, 2, 3, 4}
a & b  # Intersection: {2, 3}
a - b  # Difference: {1}
```

### Booleans

```python
is_active = True
is_admin = False

# So sánh
10 > 5    # True
10 == 10  # True
10 != 5   # True

# Logic
True and False  # False
True or False   # True
not True        # False
```

## 4. Cấu trúc điều khiển

### If-elif-else

```python
age = 20

if age < 18:
    print("Minor")
elif age < 65:
    print("Adult")
else:
    print("Senior")

# Ternary operator
status = "Adult" if age >= 18 else "Minor"
```

### For Loop

```python
# Duyệt list
fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print(fruit)

# Range
for i in range(5):        # 0, 1, 2, 3, 4
    print(i)

for i in range(1, 6):     # 1, 2, 3, 4, 5
    print(i)

for i in range(0, 10, 2): # 0, 2, 4, 6, 8
    print(i)

# Enumerate
for index, fruit in enumerate(fruits):
    print(f"{index}: {fruit}")

# Dict
person = {"name": "John", "age": 30}
for key, value in person.items():
    print(f"{key}: {value}")
```

### While Loop

```python
count = 0
while count < 5:
    print(count)
    count += 1

# Break và Continue
for i in range(10):
    if i == 3:
        continue  # Bỏ qua 3
    if i == 7:
        break     # Dừng tại 7
    print(i)
```

## 5. Functions (Hàm)

```python
# Định nghĩa hàm
def greet(name: str) -> str:
    """Greet a person by name."""
    return f"Hello, {name}!"

# Gọi hàm
message = greet("Python")

# Default parameters
def greet(name: str, greeting: str = "Hello") -> str:
    return f"{greeting}, {name}!"

# *args và **kwargs
def sum_all(*args):
    return sum(args)

sum_all(1, 2, 3, 4)  # 10

def print_info(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")

print_info(name="John", age=30)

# Lambda functions
square = lambda x: x ** 2
square(5)  # 25

# Map, Filter, Reduce
numbers = [1, 2, 3, 4, 5]
squared = list(map(lambda x: x**2, numbers))    # [1, 4, 9, 16, 25]
evens = list(filter(lambda x: x % 2 == 0, numbers))  # [2, 4]
```

## 6. List Comprehensions

```python
# Basic
squares = [x**2 for x in range(5)]  # [0, 1, 4, 9, 16]

# With condition
evens = [x for x in range(10) if x % 2 == 0]  # [0, 2, 4, 6, 8]

# Dict comprehension
squares_dict = {x: x**2 for x in range(5)}  # {0:0, 1:1, 2:4, 3:9, 4:16}

# Set comprehension
unique = {x % 3 for x in range(10)}  # {0, 1, 2}
```

## 7. Exception Handling

```python
try:
    result = 10 / 0
except ZeroDivisionError as e:
    print(f"Error: {e}")
except Exception as e:
    print(f"Unexpected error: {e}")
else:
    print("Success!")
finally:
    print("Cleanup code here")

# Raise exception
def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b
```

## 8. Modules và Packages

```python
# Import module
import os
import json
from datetime import datetime
from typing import List, Dict, Optional

# Tạo module riêng: my_module.py
# Sau đó import: from my_module import my_function
```

## Tài liệu tham khảo

- [Python Official Tutorial](https://docs.python.org/3/tutorial/)
- [Learn Python](https://www.learnpython.org/)
- [Python Tips](https://book.pythontips.com/en/latest/)
