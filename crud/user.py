from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from db.models.user import User
from schemas.user import UserCreate, UserRead, UserUpdate


async def create_user(session: AsyncSession, user: UserCreate) -> UserRead:
    user = User(**user.model_dump())
    session.add(user)
    await session.commit()
    await session.refresh(user)
    return UserRead.model_validate(user)


async def get_user(session: AsyncSession, user_id: int) -> UserRead | None:
    result = await session.execute(select(User).where(User.id == user_id))
    user = result.scalar_one_or_none()
    return UserRead.model_validate(user) if user else None


async def update_user(session: AsyncSession, user_update: UserUpdate) -> UserRead | None:
    result = await session.execute(select(User).where(User.id == user_update.id))
    user = result.scalar_one_or_none()
    if user:
        for field, value in user_update.model_dump(exclude_unset=True).items():
            setattr(user, field, value)
        await session.commit()
        await session.refresh(user)
    return UserRead.model_validate(user) if user else None


async def delete_user(session: AsyncSession, user_id: int) -> bool:
    result = await session.execute(select(User).where(User.id == user_id))
    user = result.scalar_one_or_none()
    if user:
        await session.delete(user)
        await session.commit()
        return True
    return False
