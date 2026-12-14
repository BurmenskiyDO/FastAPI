import asyncio

from db.db import Base, engine
import db.models.user
import db.models.storage

async def create_tables():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

if __name__ == "__main__":
    asyncio.run(create_tables())    
