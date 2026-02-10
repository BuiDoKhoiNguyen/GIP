import asyncio
from sqlalchemy import select

from app.core import AsyncSessionLocal, init_database, close_database
from app.models import User, Post


async def main() -> None:
    await init_database()

    async with AsyncSessionLocal() as session:
        user = User(
            username="demo_user",
            email="demo@example.com",
            full_name="Demo User",
        )
        session.add(user)
        await session.commit()
        await session.refresh(user)

        post = Post(
            title="Bài viết demo",
            content="Đây là nội dung bài viết demo.",
            author_id=user.id,
            is_published=True,
        )
        session.add(post)
        await session.commit()
        await session.refresh(post)

        result = await session.execute(select(User))
        users = result.scalars().all()

        print("\n Users trong database:")
        for u in users:
            print(f"- {u.id}: {u.username} ({u.email})")

        result = await session.execute(select(Post))
        posts = result.scalars().all()

        print("\n Posts trong database:")
        for p in posts:
            print(f"- {p.id}: {p.title} (author_id={p.author_id})")

    await close_database()


if __name__ == "__main__":
    asyncio.run(main())
