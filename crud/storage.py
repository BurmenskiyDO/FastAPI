from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from db.models.storage import Storage
from schemas.storage import StorageCreate, StorageRead, StorageUpdate


async def create_storage(session: AsyncSession, storage: StorageCreate) -> StorageRead:
    storage = Storage(**storage.model_dump())
    session.add(storage)
    await session.commit()
    await session.refresh(storage)
    return StorageRead.model_validate(storage)


async def get_storage(session: AsyncSession, storage_id: int) -> StorageRead | None:
    result = await session.execute(select(Storage).where(Storage.id == storage_id))
    storage = result.scalar_one_or_none()
    return StorageRead.model_validate(storage) if storage else None


async def update_storage(session: AsyncSession,storage_id: int, storage_update: StorageUpdate) -> StorageRead | None:
    result = await session.execute(select(Storage).where(Storage.id == storage_id))
    storage = result.scalar_one_or_none()
    if storage:
        for field, value in storage_update.model_dump(exclude_unset=True).items():
            setattr(storage, field, value)
        await session.commit()
        await session.refresh(storage)
    return StorageRead.model_validate(storage) if storage else None


async def delete_storage(session: AsyncSession, storage_id: int) -> bool:
    result = await session.execute(select(Storage).where(Storage.id == storage_id))
    storage = result.scalar_one_or_none()
    if storage:
        await session.delete(storage)
        await session.commit()
        return True
    return False