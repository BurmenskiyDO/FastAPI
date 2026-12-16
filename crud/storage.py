from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.exc import SQLAlchemyError
from db.models.storage import Storage
from schemas.storage import StorageCreate, StorageRead, StorageUpdate


async def create_storage(session: AsyncSession, storage: StorageCreate) -> StorageRead:
    try:
        storage = Storage(**storage.model_dump())
        session.add(storage)
        await session.commit()
        await session.refresh(storage)
        return StorageRead.model_validate(storage)
    except SQLAlchemyError:
        await session.rollback()
        raise


async def get_storage(session: AsyncSession, storage_id: int) -> StorageRead | None:
    result = await session.execute(select(Storage).where(Storage.id == storage_id))
    storage = result.scalar_one_or_none()
    return StorageRead.model_validate(storage) if storage else None


async def update_storage(session: AsyncSession,storage_id: int, storage_update: StorageUpdate) -> StorageRead | None:
    try:
        result = await session.execute(select(Storage).where(Storage.id == storage_id))
        storage = result.scalar_one_or_none()
        if storage:
            for field, value in storage_update.model_dump(exclude_unset=True,exclude_none=True).items():
                setattr(storage, field, value)
            await session.commit()
            await session.refresh(storage)
        return StorageRead.model_validate(storage) if storage else None
    except SQLAlchemyError:
        await session.rollback()
        raise


async def delete_storage(session: AsyncSession, storage_id: int) -> bool:
    try:
        result = await session.execute(select(Storage).where(Storage.id == storage_id))
        storage = result.scalar_one_or_none()
        if storage:
            await session.delete(storage)
            await session.commit()
            return True
        return False
    except SQLAlchemyError:
        await session.rollback()
        raise
    
async def list_storages(session:AsyncSession, offset:int = 0, limit:int=10) -> list[StorageRead]:
    result = await session.execute(select(Storage).order_by(Storage.id).offset(offset).limit(limit))
    storages = result.scalars().all()
    return storages