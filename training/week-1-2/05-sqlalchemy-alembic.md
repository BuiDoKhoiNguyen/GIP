# SQLAlchemy và Alembic - Lý Thuyết

## 1. SQLAlchemy là gì?

SQLAlchemy là **ORM (Object-Relational Mapping)** cho Python, giúp:

- Làm việc với database bằng Python objects
- Không cần viết SQL thuần
- Hỗ trợ nhiều databases (PostgreSQL, MySQL, SQLite, etc.)

## 2. Kiến trúc SQLAlchemy

```
┌─────────────────────┐
│   Application Code  │
├─────────────────────┤
│   SQLAlchemy ORM    │  ← Models, Sessions
├─────────────────────┤
│  SQLAlchemy Core    │  ← Engine, Connection
├─────────────────────┤
│     DBAPI/Driver    │  ← psycopg2, pymysql
├─────────────────────┤
│      Database       │  ← PostgreSQL, MySQL
└─────────────────────┘
```

## 3. Setup cơ bản

```python
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# Database URL format:
# postgresql://user:password@host:port/dbname
# mysql://user:password@host:port/dbname
# sqlite:///./database.db

DATABASE_URL = "postgresql://postgres:password@localhost:5432/mydb"

# Create engine
engine = create_engine(
    DATABASE_URL,
    pool_size=5,        # Connection pool size
    max_overflow=10,    # Extra connections when pool is full
    echo=True           # Log SQL queries (for debugging)
)

# Create session factory
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

# Base class for models
Base = declarative_base()
```

## 4. Defining Models

```python
from datetime import datetime
from sqlalchemy import (
    Column, Integer, String, Text, Boolean,
    DateTime, ForeignKey, Float, Enum
)
from sqlalchemy.orm import relationship, Mapped, mapped_column

# SQLAlchemy 2.0 style (recommended)
class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    username: Mapped[str] = mapped_column(String(50), unique=True, nullable=False)
    email: Mapped[str] = mapped_column(String(255), unique=True, nullable=False)
    hashed_password: Mapped[str] = mapped_column(String(255), nullable=False)
    is_active: Mapped[bool] = mapped_column(default=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    # Relationship
    posts: Mapped[list["Post"]] = relationship("Post", back_populates="author")

    def __repr__(self):
        return f"<User(id={self.id}, username='{self.username}')>"


class Post(Base):
    __tablename__ = "posts"

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(200), nullable=False)
    content: Mapped[str] = mapped_column(Text)
    author_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    # Relationship
    author: Mapped["User"] = relationship("User", back_populates="posts")
```

## 5. CRUD Operations

### Create

```python
from sqlalchemy.orm import Session

def create_user(session: Session, username: str, email: str, password: str) -> User:
    user = User(
        username=username,
        email=email,
        hashed_password=password  # Should be hashed!
    )
    session.add(user)
    session.commit()
    session.refresh(user)  # Refresh to get generated ID
    return user

# Usage
with SessionLocal() as session:
    user = create_user(session, "john", "john@example.com", "hashed_pass")
```

### Read

```python
def get_user_by_id(session: Session, user_id: int) -> User | None:
    return session.get(User, user_id)

def get_user_by_username(session: Session, username: str) -> User | None:
    return session.query(User).filter(User.username == username).first()

def get_all_users(session: Session, skip: int = 0, limit: int = 10) -> list[User]:
    return session.query(User).offset(skip).limit(limit).all()

def search_users(session: Session, query: str) -> list[User]:
    return session.query(User).filter(
        User.username.ilike(f"%{query}%")
    ).all()
```

### Update

```python
def update_user(session: Session, user_id: int, **kwargs) -> User | None:
    user = session.get(User, user_id)
    if user:
        for key, value in kwargs.items():
            setattr(user, key, value)
        session.commit()
        session.refresh(user)
    return user

# Usage
with SessionLocal() as session:
    updated = update_user(session, 1, email="new@example.com")
```

### Delete

```python
def delete_user(session: Session, user_id: int) -> bool:
    user = session.get(User, user_id)
    if user:
        session.delete(user)
        session.commit()
        return True
    return False
```

## 6. Query API

```python
from sqlalchemy import and_, or_, desc, asc, func

# Basic filters
users = session.query(User).filter(User.is_active == True).all()

# Multiple conditions
users = session.query(User).filter(
    and_(
        User.is_active == True,
        User.created_at > datetime(2024, 1, 1)
    )
).all()

# OR condition
users = session.query(User).filter(
    or_(
        User.username == "admin",
        User.email.like("%@admin.com")
    )
).all()

# Ordering
users = session.query(User).order_by(desc(User.created_at)).all()

# Pagination
users = session.query(User).offset(10).limit(10).all()

# Count
count = session.query(User).filter(User.is_active == True).count()

# Aggregate
from sqlalchemy import func
result = session.query(func.count(User.id)).scalar()

# Exists
exists = session.query(User).filter(User.email == "test@example.com").first() is not None

# Join
posts = session.query(Post).join(User).filter(User.username == "john").all()
```

## 7. Session Management

```python
from contextlib import contextmanager

@contextmanager
def get_db():
    """Dependency for getting database session."""
    session = SessionLocal()
    try:
        yield session
        session.commit()
    except Exception:
        session.rollback()
        raise
    finally:
        session.close()

# Usage
with get_db() as session:
    user = create_user(session, "alice", "alice@example.com", "pass")
```

## 8. Alembic - Database Migrations

### Cài đặt và khởi tạo

```bash
pip install alembic

# Khởi tạo Alembic
alembic init alembic
```

### Cấu trúc thư mục

```
project/
├── alembic/
│   ├── versions/       # Migration files
│   ├── env.py          # Environment configuration
│   └── script.py.mako  # Migration template
├── alembic.ini         # Alembic configuration
└── app/
    └── models.py       # SQLAlchemy models
```

### Cấu hình env.py

```python
# alembic/env.py
from logging.config import fileConfig
from sqlalchemy import engine_from_config, pool
from alembic import context

# Import your models
from app.models import Base
from app.config import DATABASE_URL

config = context.config
config.set_main_option("sqlalchemy.url", DATABASE_URL)

target_metadata = Base.metadata

def run_migrations_online():
    connectable = engine_from_config(
        config.get_section(config.config_ini_section),
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )

    with connectable.connect() as connection:
        context.configure(
            connection=connection,
            target_metadata=target_metadata,
        )

        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
```

### Tạo Migration

```bash
# Auto-generate từ model changes
alembic revision --autogenerate -m "create_users_table"

# Tạo migration trống
alembic revision -m "add_phone_column"
```

### Migration file example

```python
# alembic/versions/xxx_create_users_table.py
"""create users table

Revision ID: abc123
Revises:
Create Date: 2024-01-01 00:00:00.000000

"""
from alembic import op
import sqlalchemy as sa


revision = 'abc123'
down_revision = None
branch_labels = None
depends_on = None


def upgrade():
    op.create_table(
        'users',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('username', sa.String(50), nullable=False),
        sa.Column('email', sa.String(255), nullable=False),
        sa.Column('is_active', sa.Boolean(), default=True),
        sa.Column('created_at', sa.DateTime(), nullable=True),
        sa.PrimaryKeyConstraint('id'),
        sa.UniqueConstraint('username'),
        sa.UniqueConstraint('email'),
    )
    op.create_index('ix_users_email', 'users', ['email'])


def downgrade():
    op.drop_index('ix_users_email', table_name='users')
    op.drop_table('users')
```

### Chạy Migrations

```bash
# Upgrade to latest
alembic upgrade head

# Upgrade từng step
alembic upgrade +1

# Downgrade
alembic downgrade -1
alembic downgrade base  # Về initial state

# Xem current revision
alembic current

# Xem history
alembic history --verbose

# Xem SQL mà không chạy
alembic upgrade head --sql
```

## 9. Common Patterns

### Repository Pattern

```python
from abc import ABC, abstractmethod
from typing import Generic, TypeVar

T = TypeVar("T")


class BaseRepository(ABC, Generic[T]):
    @abstractmethod
    def get_by_id(self, id: int) -> T | None:
        pass

    @abstractmethod
    def get_all(self, skip: int = 0, limit: int = 10) -> list[T]:
        pass

    @abstractmethod
    def create(self, entity: T) -> T:
        pass

    @abstractmethod
    def update(self, entity: T) -> T:
        pass

    @abstractmethod
    def delete(self, id: int) -> bool:
        pass


class UserRepository(BaseRepository[User]):
    def __init__(self, session: Session):
        self._session = session

    def get_by_id(self, id: int) -> User | None:
        return self._session.get(User, id)

    def get_all(self, skip: int = 0, limit: int = 10) -> list[User]:
        return self._session.query(User).offset(skip).limit(limit).all()

    def create(self, user: User) -> User:
        self._session.add(user)
        self._session.flush()
        return user

    def update(self, user: User) -> User:
        self._session.merge(user)
        self._session.flush()
        return user

    def delete(self, id: int) -> bool:
        user = self.get_by_id(id)
        if user:
            self._session.delete(user)
            self._session.flush()
            return True
        return False
```

## 10. Best Practices

1. **Sử dụng Session đúng cách**: Commit/rollback/close
2. **Đừng để sessions mở lâu**: Sử dụng context manager
3. **Sử dụng migrations**: Không modify database manually
4. **Index các columns thường query**: Improve performance
5. **Sử dụng relationships**: Tránh N+1 query problem

## Tài liệu tham khảo

- [SQLAlchemy Documentation](https://docs.sqlalchemy.org/)
- [Alembic Documentation](https://alembic.sqlalchemy.org/)
