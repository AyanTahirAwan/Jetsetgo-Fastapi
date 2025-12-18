from fastapi import APIRouter
from fapigetdb import get_db
import fapipydantic_schema as schemas
import fastapi_crud_func as cruds
import auth.auth_crud as crud
from fastapi import Depends


router = APIRouter(tags=["Passenger"])

#get all passengers (working)
@router.get("/", response_model=list[schemas.PassengerRead])
async def get_passengers(skip: int = 0, limit: int = 10,db= Depends(get_db)):
    return crud.get_passenger(db=db, skip=skip, limit=limit)

#create (working)
@router.post("/", response_model=schemas.PassengerRead)
async def post_passengers(passenger: schemas.PassengerCreate,db= Depends(get_db)):
    return cruds.add_passenger(db=db, passenger= passenger)

#update (working)
@router.put("/{passenger_id}", response_model=schemas.PassengerRead)
async def put_passengers(passenger_id: int, updated_passenger: schemas.PassengerUpdate,db= Depends(get_db) ):
    return cruds.update_passenger(db=db,passenger_id=passenger_id, updated_passenger=updated_passenger)

#delete

@router.delete("/{passengers_id}", response_model=schemas.PassengerDelete)
async def delete_passengers(passengers_id: int,db= Depends(get_db)):
    success= cruds.delete_passenger(db=db, passengers_id= passengers_id)
    return {"status": success}