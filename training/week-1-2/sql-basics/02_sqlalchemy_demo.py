"""
Demo SQLAlchemy cơ bản.

File này demo cách sử dụng SQLAlchemy ORM với SQLite.
Chạy: python 01_sqlalchemy_demo.py
"""

from datetime import datetime
from typing import Optional

from sqlalchemy import (
    create_engine,
    Column,
    Integer,
    String,
    Boolean,
    DateTime,
    ForeignKey,
)
from sqlalchemy.orm import sessionmaker, declarative_base, relationship, Session


# ============================================
# 1. Setup Database
# ============================================

# Sử dụng SQLite in-memory cho demo
DATABASE_URL = "sqlite:///./demo.db"

# Create engine
engine = create_engine(DATABASE_URL, echo=True)  # Log SQL queries

# Create session factory
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base class cho models
Base = declarative_base()


# ============================================
# 2. Define Models
# ============================================


class User(Base):
    """User model."""

    __tablename__ = "users"

    id = Column(Integer, primary_key=True, autoincrement=True)
    username = Column(String(50), unique=True, nullable=False)
    email = Column(String(255), unique=True, nullable=False)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    # Relationship
    posts = relationship("Post", back_populates="author")

    def __repr__(self) -> str:
        return f"<User(id={self.id}, username='{self.username}')>"


class Post(Base):
    """Post model."""

    __tablename__ = "posts"

    id = Column(Integer, primary_key=True, autoincrement=True)
    title = Column(String(200), nullable=False)
    content = Column(String(1000))
    author_id = Column(Integer, ForeignKey("users.id"))
    created_at = Column(DateTime, default=datetime.utcnow)

    # Relationship
    author = relationship("User", back_populates="posts")

    def __repr__(self) -> str:
        return f"<Post(id={self.id}, title='{self.title}')>"


# ============================================
# 3. CRUD Operations
# ============================================


def create_user(session: Session, username: str, email: str) -> User:
    """Create a new user."""
    user = User(username=username, email=email)
    session.add(user)
    session.commit()
    session.refresh(user)
    return user


def get_user_by_id(session: Session, user_id: int) -> Optional[User]:
    """Get user by ID."""
    return session.query(User).filter(User.id == user_id).first()


def get_user_by_username(session: Session, username: str) -> Optional[User]:
    """Get user by username."""
    return session.query(User).filter(User.username == username).first()


def get_all_users(session: Session) -> list[User]:
    """Get all users."""
    return session.query(User).all()


def update_user(session: Session, user_id: int, **kwargs) -> Optional[User]:
    """Update user fields."""
    user = session.query(User).filter(User.id == user_id).first()
    if user:
        for key, value in kwargs.items():
            setattr(user, key, value)
        session.commit()
        session.refresh(user)
    return user


def delete_user(session: Session, user_id: int) -> bool:
    """Delete user by ID."""
    user = session.query(User).filter(User.id == user_id).first()
    if user:
        session.delete(user)
        session.commit()
        return True
    return False


def create_post(session: Session, title: str, content: str, author_id: int) -> Post:
    """Create a new post."""
    post = Post(title=title, content=content, author_id=author_id)
    session.add(post)
    session.commit()
    session.refresh(post)
    return post


# ============================================
# 4. Demo
# ============================================


def main() -> None:
    """Run demo."""
    print("=" * 60)
    print("SQLAlchemy Demo")
    print("=" * 60)

    # Create tables
    print("\n1. Creating tables...")
    Base.metadata.create_all(bind=engine)

    # Create session
    session = SessionLocal()

    try:
        # Create users
        print("\n2. Creating users...")
        user1 = create_user(session, "john_doe", "john@example.com")
        user2 = create_user(session, "jane_smith", "jane@example.com")
        print(f"Created: {user1}")
        print(f"Created: {user2}")

        # Create posts
        print("\n3. Creating posts...")
        post1 = create_post(session, "Hello World", "My first post!", user1.id)
        post2 = create_post(
            session, "Python Tips", "Some cool Python tips...", user1.id
        )
        print(f"Created: {post1}")
        print(f"Created: {post2}")

        # Query users
        print("\n4. Querying users...")
        users = get_all_users(session)
        for user in users:
            print(f"  {user}")

        # Query with relationship
        print("\n5. User with posts...")
        john = get_user_by_username(session, "john_doe")
        if john:
            print(f"User: {john}")
            for post in john.posts:
                print(f"  - {post.title}")

        # Update user
        print("\n6. Updating user...")
        updated = update_user(session, user2.id, email="jane.new@example.com")
        print(f"Updated: {updated}")

        # Query with filter
        print("\n7. Query active users...")
        active_users = session.query(User).filter(User.is_active == True).all()
        for user in active_users:
            print(f"  Active: {user}")

    finally:
        session.close()

    print("\n" + "=" * 60)
    print("Demo completed!")
    print("=" * 60)


if __name__ == "__main__":
    main()
