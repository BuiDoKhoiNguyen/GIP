# SQLAlchemy & Alembic Demo

## Cấu trúc

```
app/
├── core/
│   ├── config.py      # Cấu hình DB
│   └── database.py    # Async engine & session
└── models/
    └── user.py        # User & Post models
```

## Cách chạy

```bash
python -m venv .venv
source .venv/bin/activate

pip install -r requirements.txt

cp .env.example .env

alembic upgrade head

python main.py
```

## Alembic Commands

```bash
# Tạo migration mới
alembic revision --autogenerate -m "message"

# Apply migrations
alembic upgrade head

# Rollback 1 version
alembic downgrade -1

# Xem history
alembic history
```