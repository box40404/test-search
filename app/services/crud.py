from sqlalchemy import select
from sqlmodel import col
from app.db.session import SessionDep
from app.models.post import Post

async def get_all_posts(session: SessionDep) -> list[Post]:
    res = await session.execute(select(Post))
    return res.scalars().all()

async def get_posts(session: SessionDep, ids: list[int]):
    res = await session.execute(
        select(Post)
        .where(col(Post.id)
        .in_(ids))
        .order_by(col(Post.created_date).desc())
        .limit(20)
    )

    return res.scalars().all()

async def delete_post(session: SessionDep, id: int):
    post = await session.get(Post, id)
    await session.delete(post)

    await session.commit()
