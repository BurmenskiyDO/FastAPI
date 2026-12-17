from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.exc import SQLAlchemyError
from db.models.user import User
from schemas.user import UserCreate, UserRead, UserUpdate


async def create_user(session: AsyncSession, user: UserCreate) -> UserRead:
    user = User(**user.model_dump())
    session.add(user)
    try:
        await session.commit()
        await session.refresh(user)
    except SQLAlchemyError:
        await session.rollback()
        raise
    return UserRead.model_validate(user)


async def get_user(session: AsyncSession, user_id: int) -> UserRead | None:
    result = await session.execute(select(User).where(User.id == user_id))
    user = result.scalar_one_or_none()
    return UserRead.model_validate(user) if user else None


async def update_user(session: AsyncSession,user_id: int, user_update: UserUpdate) -> UserRead | None:
    try:
        result = await session.execute(select(User).where(User.id == user_id))
        user = result.scalar_one_or_none()
        if user:
            for field, value in user_update.model_dump(exclude_unset=True,exclude_none=True).items():
                setattr(user, field, value)
            await session.commit()
            await session.refresh(user)
        return UserRead.model_validate(user) if user else None
    except SQLAlchemyError:
        await session.rollback()
        raise


async def delete_user(session: AsyncSession, user_id: int) -> bool:
    try:
        result = await session.execute(select(User).where(User.id == user_id))
        user = result.scalar_one_or_none()
        if user:
            await session.delete(user)
            await session.commit()
            return True
        return False
    except SQLAlchemyError:
        await session.rollback()
        raise

async def list_users(session:AsyncSession,offset:int = 0, limit:int = 10) -> list[UserRead]:
    result = await session.execute(select(User).order_by(User.id).offset(offset).limit(limit))
    users = result.scalars().all()
    return [UserRead.model_validate(user) for user in users]


async def get_user_by_mail(session:AsyncSession,email:str)-> User | None:
    result = await session.execute(select(User).where(User.email==email))
    return result.scalar_one_or_none()
        