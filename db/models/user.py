from db.db import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
from db.models.associations import user_storage_association
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from db.models.storage import Storage
    
class User(Base):
    __tablename__ = "users"
    id: Mapped[int] = mapped_column(primary_key=True)
    username: Mapped[str] = mapped_column(unique=True,nullable=False)
    password: Mapped[str] = mapped_column(nullable=False)
    email: Mapped[str] = mapped_column(nullable=False)
    
    storages: Mapped[list["Storage"]] = relationship(secondary=user_storage_association, back_populates="users")