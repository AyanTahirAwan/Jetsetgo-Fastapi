from fastapi import APIRouter
from fapigetdb import get_db
import fapipydantic_schema as schemas
from auth import auth_crud as crud
from fastapi import Depends

router= APIRouter(tags=["Users"])

@router.get("/users", response_model=list[schemas.UserRead])
async def get_user(skip: int = 0 , limit: int =10, db= Depends(get_db)):
    return crud.get_user(db=db, skip=skip,limit= limit)

@router.post("/users", response_model=schemas.UserRead)
async def create_user(user: schemas.UserCreate, db= Depends(get_db)):
    return crud.create_user(user=user, db=db)

@router.post("/users/{user_id}", response_model=schemas.UserRead)
async def update_user(user_id: int, updated_user: schemas.UserUpdate, db= Depends(get_db)):
    return crud.update_User(user_id = user_id, updated_user= updated_user,db = db)

@router.delete("/users/{user_id}", response_model=schemas.UserRead)
async def delete_user(user_id: int, db= Depends(get_db)):
    crud.delete_User(user_id= user_id, db=db)
    return { str : " Success."}
@router.post("/auth/login", response_model=schemas.Token)
async def login_user(user: schemas.UserLogin, db= Depends(get_db)):
    return crud.login_user(user=user, db=db)

