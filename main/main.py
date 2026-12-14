from db.db import get_db

from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import FastAPI, Depends, HTTPException, Response, status

import crud.user as user_crud 
import crud.storage as storage_crud

from schemas.storage import StorageCreate, StorageRead, StorageUpdate
from schemas.user import UserCreate, UserRead, UserUpdate

app = FastAPI()


@app.post("/users", response_model=UserRead, status_code=status.HTTP_201_CREATED)
async def add_user(user_create: UserCreate, session: AsyncSession = Depends(get_db)):
    add_user = await user_crud.create_user(session, user_create)
    return add_user


@app.get("/users/{user_id}", response_model=UserRead)
async def get_user(user_id: int, session: AsyncSession = Depends(get_db)):
    get_user = await user_crud.get_user(session, user_id)
    if not get_user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    return get_user


@app.delete("/users/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_user(user_id: int, session: AsyncSession = Depends(get_db)):
    user_delete = await user_crud.delete_user(session, user_id)
    if not user_delete:     
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    return Response(status_code=status.HTTP_204_NO_CONTENT)


@app.patch("/users/{user_id}", response_model=UserRead)
async def update_user(user_id: int, user_update: UserUpdate, session: AsyncSession = Depends(get_db)):
    user_update.id = user_id
    updated_user = await user_crud.update_user(session, user_update)
    if not updated_user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    return updated_user


@app.post("/storages", response_model=StorageRead, status_code=status.HTTP_201_CREATED)
async def add_storage(storage_create: StorageCreate, session: AsyncSession = Depends(get_db)):
    storage = await storage_crud.create_storage(session,storage_create)
    return storage


@app.get("/storages/{storage_id}", response_model=StorageRead)
async def get_storage(storage_id: int, session: AsyncSession = Depends(get_db)):
    storage = await storage_crud.get_storage(session, storage_id)
    if not storage:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Storage not found")
    return storage

@app.patch("/storages/{storage_id}", response_model=StorageRead)
async def update_storage(storage_id: int, storage_update: StorageUpdate, session: AsyncSession = Depends(get_db)):
    storage_update.id = storage_id
    updated_storage = await storage_crud.update_storage(session, storage_update)
    if not updated_storage:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Storage not found")
    return updated_storage

@app.delete("/storages/{storage_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_storage(storage_id: int, session: AsyncSession = Depends(get_db)):
    storage_delete = await storage_crud.delete_storage(session, storage_id)
    if not storage_delete:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Storage not found")
    return Response(status_code=status.HTTP_204_NO_CONTENT)


