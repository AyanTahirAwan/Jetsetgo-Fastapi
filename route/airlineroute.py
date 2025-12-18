from fastapi import APIRouter
from fapigetdb import get_db
import fapipydantic_schema as schemas
import auth.auth_crud as crud
import fastapi_crud_func as cruds
from fastapi import Depends

router = APIRouter(tags=["Airlines"])

#get all airlines (working)
@router.get("/", response_model=list[schemas.AirlineRead])
async def list_all_airlines(skip: int= 0,limit: int= 10,db= Depends(get_db)):
    return crud.get_all_airlines(db=db, skip=skip, limit=limit)

#list user airlines 
@router.get("/airline/my/{airline_id}", response_model=schemas.AirlineRead)
async def get_my_airlines(airline_id: int, db= Depends(get_db)):
    return cruds.get_my_airline(airline_id= airline_id, db=db)


@router.get("/{airline_id}", response_model=schemas.AirlineRead)
async def get_airline(airline_id: int, db= Depends(get_db)):
    return crud.get_airline(db=db, airline_id= airline_id)

#create (working)
@router.post("/", response_model=schemas.AirlineRead)
async def post_airlines(airline: schemas.AirlineCreate,db= Depends(get_db)):
    return crud.create_airline(db=db, airline= airline)

#update (working)
@router.put("/{airline_id}", response_model=schemas.AirlineRead)
async def put_airlines(airline_id: int, updated_airline: schemas.AirlineUpdate,db= Depends(get_db) ):
    return crud.update_airline(db=db,airline_id=airline_id, updated_airline=updated_airline)

#delete (working)

@router.delete("/{airline_id}", response_model=schemas.AirlineDelete)
async def delete_airlines(airline_id: int,db= Depends(get_db)):
    return crud.delete_airline(db=db, airline_id= airline_id)

