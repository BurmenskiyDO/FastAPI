from sqlalchemy import Column, ForeignKey, Table
from db.db import Base


user_storage_association = Table(
    "user_storage",
    Base.metadata,
    Column("user_id",ForeignKey("users.id",ondelete="CASCADE"),primary_key=True),
    Column("storage_id",ForeignKey("storages.id",ondelete="CASCADE"),primary_key=True))