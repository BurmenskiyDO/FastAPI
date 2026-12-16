from db.db import get_db
from log.logger import logger

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.exc import IntegrityError

from fastapi import FastAPI, Depends, HTTPException, Query, Response, status

import crud.user as user_crud 
import crud.storage as storage_crud

from schemas.storage import StorageCreate, StorageRead, StorageUpdate
from schemas.user import UserCreate, UserRead, UserUpdate

app = FastAPI()


@app.post("/users", response_model=UserRead, status_code=status.HTTP_201_CREATED)
async def add_user(user_create: UserCreate, session: AsyncSession = Depends(get_db)):
    try:
        add_user = await user_crud.create_user(session, user_create)
        logger.info(f"User created: {add_user.id}")
        return add_user
    except IntegrityError:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="User with this email already exists")


@app.get("/users/{user_id}", response_model=UserRead)
async def get_user(user_id: int, session: AsyncSession = Depends(get_db)):
    get_user = await user_crud.get_user(session, user_id)
    if not get_user:
        logger.warning(f"User with id {user_id} not found(CREATE)")
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    logger.info(f"User retrieved: {get_user.id}")
    return get_user


@app.delete("/users/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_user(user_id: int, session: AsyncSession = Depends(get_db)):
    user_delete = await user_crud.delete_user(session, user_id)
    if not user_delete:     
        logger.warning(f"User with id {user_id} not found(DELETE)")
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    logger.info(f"User deleted: {user_id}")
    return Response(status_code=status.HTTP_204_NO_CONTENT)


@app.patch("/users/{user_id}", response_model=UserRead)
async def update_user(user_id: int, user_update: UserUpdate, session: AsyncSession = Depends(get_db)):
    try:
        updated_user = await user_crud.update_user(session, user_id, user_update)
        if not updated_user:
            logger.warning(f"User with id {user_id} not found(Update)")
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
        logger.info(f"User updated: {updated_user.id}")
        return updated_user
    except IntegrityError:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="User with this email already exists")
    
@app.get("/users", response_model=list[UserRead])
async def list_users(offset:int = Query(default=0,ge=0),limit:int=Query(default=10,ge=0),session:AsyncSession = Depends(get_db)):
    users = await user_crud.list_users(session,offset,limit)
    return users


@app.post("/storages", response_model=StorageRead, status_code=status.HTTP_201_CREATED)
async def add_storage(storage_create: StorageCreate, session: AsyncSession = Depends(get_db)):
    storage = await storage_crud.create_storage(session, storage_create)
    logger.info(f"Storage created: {storage.id}")
    return storage


@app.get("/storages/{storage_id}", response_model=StorageRead)
async def get_storage(storage_id: int, session: AsyncSession = Depends(get_db)):
    storage = await storage_crud.get_storage(session, storage_id)
    if not storage:
        logger.warning(f"Storage with id {storage_id} not found(GET)")
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Storage not found")
    logger.info(f"Storage retrieved: {storage.id}")
    return storage

@app.patch("/storages/{storage_id}", response_model=StorageRead)
async def update_storage(storage_id: int, storage_update: StorageUpdate, session: AsyncSession = Depends(get_db)):
    updated_storage = await storage_crud.update_storage(session,storage_id, storage_update)
    if not updated_storage:
        logger.warning(f"Storage with id {storage_id} not found(UPDATE)")
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Storage not found")
    logger.info(f"Storage updated: {updated_storage.id}")
    return updated_storage

@app.delete("/storages/{storage_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_storage(storage_id: int, session: AsyncSession = Depends(get_db)):
    storage_delete = await storage_crud.delete_storage(session, storage_id)
    if not storage_delete:
        logger.warning(f"Storage with id {storage_id} not found(DELETE)")
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Storage not found")
    logger.info(f"Storage deleted: {storage_id}")
    return Response(status_code=status.HTTP_204_NO_CONTENT)


@app.get("/storages", response_model=list[StorageRead])
async def list_storages(offset:int=Query(default=0,ge=0),limit:int=Query(default=10,ge=0),session:AsyncSession = Depends(get_db)):
    storages = await storage_crud.list_storages(session,offset,limit)
    return storages