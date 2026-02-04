# Week 1-2: Python Cơ bản + Git + SQL

## Mục tiêu

- Làm quen cú pháp Python cơ bản
- Nắm coding convention theo PEP8
- Biết cách tổ chức project Python
- Hiểu và sử dụng Git cơ bản
- Thực hành Git flow và conventional commit
- Làm quen SQL cơ bản và SQLAlchemy ORM

## Cấu trúc thư mục

```
week-1-2/
├── README.md                    # File này
├── 01-python-theory.md          # Lý thuyết Python cơ bản
├── 02-pep8-style-guide.md       # Hướng dẫn PEP8
├── 03-git-theory.md             # Lý thuyết Git
├── 04-sql-theory.md             # Lý thuyết SQL
├── 05-sqlalchemy-alembic.md     # SQLAlchemy và Alembic
│
├── python-basics/               # Code examples Python
│   ├── 01_data_types.py         # Demo kiểu dữ liệu
│   ├── 02_control_structures.py # Demo cấu trúc điều khiển
│   ├── 03_functions.py          # Demo functions
│   └── 04_project_structure.py  # Demo cấu trúc project
│
├── git-basics/                  # Git examples
│   └── 01_git_practice.md       # Hướng dẫn thực hành Git
│
└── sql-basics/                  # SQL examples
    ├── 01_sql_basics.sql        # SQL cơ bản
    └── 02_sqlalchemy_demo.py    # Demo SQLAlchemy
```

## Lộ trình học

### Tuần 1: Python + Git

| Ngày | Nội dung      | Files                                       |
| ---- | ------------- | ------------------------------------------- |
| 1-2  | Python cơ bản | `01-python-theory.md`, `python-basics/*.py` |
| 3    | PEP8 Style    | `02-pep8-style-guide.md`                    |
| 4-5  | Git cơ bản    | `03-git-theory.md`, `git-basics/`           |

### Tuần 2: SQL + SQLAlchemy

| Ngày | Nội dung             | Files                                                          |
| ---- | -------------------- | -------------------------------------------------------------- |
| 1-2  | SQL cơ bản           | `04-sql-theory.md`, `sql-basics/01_sql_basics.sql`             |
| 3-5  | SQLAlchemy & Alembic | `05-sqlalchemy-alembic.md`, `sql-basics/02_sqlalchemy_demo.py` |

## Chạy Code Examples

```bash
# Di chuyển đến thư mục
cd training/week-1-2

# Chạy Python demos
python python-basics/01_data_types.py
python python-basics/02_control_structures.py
python python-basics/03_functions.py
python python-basics/04_project_structure.py

# Chạy SQLAlchemy demo
pip install sqlalchemy
python sql-basics/02_sqlalchemy_demo.py
```

## Tài liệu tham khảo

- [Learn Python](https://www.learnpython.org/)
- [PEP 8](https://peps.python.org/pep-0008/)
- [Git Documentation](https://git-scm.com/doc)
- [W3Schools SQL](https://www.w3schools.com/sql/)
- [SQLAlchemy Docs](https://docs.sqlalchemy.org/)

## Kết quả mong đợi

- [ ] Hiểu và viết được Python cơ bản
- [ ] Code theo chuẩn PEP8
- [ ] Sử dụng Git và conventional commits
- [ ] Viết được SQL queries cơ bản
- [ ] Sử dụng SQLAlchemy ORM
