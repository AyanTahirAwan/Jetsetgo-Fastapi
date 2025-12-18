from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from fapigetdb import get_db
import fapipydantic_schema as schemas
import fastapimodel as models
from auth.utils import hash_password, verify_password, create_access_token

router = APIRouter(tags=["auth"])



@router.get("/getusers", response_model=list[schemas.AirlineRead])

@router.post("/register", response_model=schemas.UserRead)
def register(user: schemas.UserCreate, db: Session= Depends(get_db)):
    

