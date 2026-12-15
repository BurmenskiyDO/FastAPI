from sqlalchemy import CheckConstraint, DateTime
from sqlalchemy.orm import Mapped, mapped_column, relationship

from db.db import Base
from db.models.associations import user_storage_association

from datetime import datetime
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from db.models.user import User
    
class Storage(Base):
    __tablename__="storages"
    __table_args__ = (CheckConstraint('expiration_date > lease_date', name='check_expiration_after_lease'),
                      CheckConstraint('size > 0', name='check_positive_size'),
                      )
    
    id: Mapped[int] = mapped_column(primary_key=True)
    size: Mapped[int] = mapped_column(nullable=False)
    lease_date: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    expiration_date: Mapped[datetime] = mapped_column(DateTime(timezone=True))
    
    users: Mapped[list["User"]] = relationship(secondary=user_storage_association,back_populates="storages")
    