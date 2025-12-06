import asyncio
from db.database import async_session, init_models
from db.models import Post, User

async def seed():
    await init_models()
    async with async_session() as session:
        session.add_all([
            User(username="alice", email="alice@example.com"),
            User(username="bob", email="bob@example.com"),
            Post(title="환영합니다", content="프로젝트 초기 샘플 게시글입니다."),
            Post(title="FastAPI + Jinja2", content="템플릿 렌더링 데모")
        ])
        await session.commit()

if __name__ == '__main__':
    asyncio.run(seed())
