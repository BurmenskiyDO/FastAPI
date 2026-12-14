from datetime import datetime
from pydantic import BaseModel, ConfigDict


class StorageCreate(BaseModel):
    size:int
    lease_date:datetime
    expiration_date:datetime
    
class StorageRead(BaseModel):
    id:int
    size:int
    lease_date:datetime
    expiration_date:datetime
    model_config = ConfigDict(from_attributes=True)
    
class StorageUpdate(BaseModel):
    size:int | None = None
    lease_date:datetime | None = None
    expiration_date:datetime | None = None
    
