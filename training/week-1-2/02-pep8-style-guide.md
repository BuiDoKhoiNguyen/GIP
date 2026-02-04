# PEP8 - Python Style Guide

## 1. Giới thiệu PEP8

PEP8 là hướng dẫn về coding style cho Python, giúp code:

- **Dễ đọc**: Nhất quán với cộng đồng Python
- **Dễ maintain**: Dễ hiểu và sửa đổi
- **Chuyên nghiệp**: Tiêu chuẩn trong industry

## 2. Indentation (Thụt lề)

```python
# ✅ Đúng: Dùng 4 spaces
def long_function_name(
        var_one, var_two,
        var_three, var_four):
    print(var_one)

# ❌ Sai: Không aligned
def long_function_name(
    var_one, var_two,
var_three, var_four):  # Sai!
    print(var_one)
```

## 3. Line Length (Độ dài dòng)

```python
# Giới hạn 79 ký tự cho code
# Giới hạn 72 ký tự cho comments/docstrings

# ✅ Chia dòng dài
result = some_function(
    argument_one,
    argument_two,
    argument_three
)

# ✅ Dùng backslash nếu cần
long_string = "This is a very long string that " \
              "needs to be split across lines"

# ✅ Implicit line continuation trong ngoặc
my_list = [
    "item1", "item2", "item3",
    "item4", "item5"
]
```

## 4. Blank Lines (Dòng trống)

```python
# 2 dòng trống TRƯỚC class và top-level functions
class MyClass:
    pass


def top_level_function():
    pass


def another_function():
    pass


# 1 dòng trống GIỮA methods trong class
class MyClass:
    def method_one(self):
        pass

    def method_two(self):
        pass
```

## 5. Imports

```python
# ✅ Đúng: Mỗi import một dòng
import os
import sys
from typing import List, Dict

# ❌ Sai
import os, sys

# Thứ tự imports:
# 1. Standard library
# 2. Third-party packages
# 3. Local application
import os
import sys

import requests
import sqlalchemy

from myapp.models import User
from myapp.utils import helper
```

## 6. Whitespace (Khoảng trắng)

```python
# ✅ Đúng
spam(ham[1], {eggs: 2})
foo = (0,)
if x == 4:
    print(x, y)
    x, y = y, x

# ❌ Sai
spam( ham[ 1 ], { eggs: 2 } )
bar = (0, )
if x == 4 :
    print(x , y)
    x , y = y , x

# ✅ Operators
i = i + 1
submitted += 1
x = x*2 - 1
hypot2 = x*x + y*y
c = (a+b) * (a-b)

# ✅ Default arguments
def munge(input: str, sep: str = None, limit: int = 1000):
    pass
```

## 7. Naming Conventions

```python
# Variables và functions: snake_case
user_name = "John"
def calculate_total():
    pass

# Constants: SCREAMING_SNAKE_CASE
MAX_SIZE = 100
DATABASE_URL = "postgresql://..."

# Classes: PascalCase
class UserAccount:
    pass

class HTTPServer:
    pass

# Private: bắt đầu với _
_internal_variable = 42
def _helper_function():
    pass

# Name mangling: bắt đầu với __
class MyClass:
    def __init__(self):
        self.__private_attr = 10
```

## 8. Comments & Docstrings

```python
# Inline comments: 2 spaces trước #
x = x + 1  # Increment counter

# Block comments
# This is a longer explanation
# that spans multiple lines
# about what the code does.


def calculate_area(length: float, width: float) -> float:
    """Calculate the area of a rectangle.

    Args:
        length: The length of the rectangle.
        width: The width of the rectangle.

    Returns:
        The area of the rectangle.

    Raises:
        ValueError: If length or width is negative.
    """
    if length < 0 or width < 0:
        raise ValueError("Dimensions must be positive")
    return length * width


class User:
    """Represents a user in the system.

    Attributes:
        username: The user's unique identifier.
        email: The user's email address.
    """

    def __init__(self, username: str, email: str):
        """Initialize a new User.

        Args:
            username: The user's unique identifier.
            email: The user's email address.
        """
        self.username = username
        self.email = email
```

## 9. Type Hints (Python 3.5+)

```python
from typing import List, Dict, Optional, Union, Tuple

def greet(name: str) -> str:
    return f"Hello, {name}"

def process_items(items: List[str]) -> Dict[str, int]:
    return {item: len(item) for item in items}

def find_user(user_id: int) -> Optional[User]:
    # Returns User or None
    pass

def get_value(data: Union[str, int]) -> str:
    return str(data)

# Python 3.10+
def process(data: str | int | None) -> str:
    pass
```

## 10. Tools để kiểm tra PEP8

### Flake8

```bash
# Cài đặt
pip install flake8

# Chạy kiểm tra
flake8 my_script.py
flake8 my_project/

# Config trong setup.cfg hoặc .flake8
[flake8]
max-line-length = 79
exclude = .git,__pycache__,venv
```

### Black (Auto-formatter)

```bash
# Cài đặt
pip install black

# Format file
black my_script.py
black my_project/

# Kiểm tra không format
black --check my_script.py
```

### isort (Import sorter)

```bash
# Cài đặt
pip install isort

# Sắp xếp imports
isort my_script.py
isort my_project/
```

### MyPy (Type checker)

```bash
# Cài đặt
pip install mypy

# Kiểm tra types
mypy my_script.py
```

## 11. Tổng kết Best Practices

| Aspect      | Convention                            |
| ----------- | ------------------------------------- |
| Indentation | 4 spaces                              |
| Line length | Max 79 characters                     |
| Blank lines | 2 before top-level, 1 between methods |
| Imports     | One per line, grouped                 |
| Variables   | snake_case                            |
| Constants   | SCREAMING_SNAKE_CASE                  |
| Classes     | PascalCase                            |
| Functions   | snake_case                            |
| Private     | \_single_underscore                   |

## Tài liệu tham khảo

- [PEP 8 Official](https://peps.python.org/pep-0008/)
- [Google Python Style Guide](https://google.github.io/styleguide/pyguide.html)
