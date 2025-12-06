import asyncio
from sqlalchemy.future import select
from db.database import async_session, init_models
from db.models import Post, User

async def verify():
    await init_models()
    async with async_session() as session:
        res = await session.execute(select(Post))
        posts = res.scalars().all()
        for p in posts:
            print(p.id, p.title, p.created_at)
        res = await session.execute(select(User))
        users = res.scalars().all()
        for u in users:
            print(u.id, u.username, u.email)

if __name__ == '__main__':
    asyncio.run(verify())
