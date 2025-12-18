from fastapi import APIRouter
from fapigetdb import get_db
import fapipydantic_schema as schemas
import fastapi_crud_func as cruds
import auth.auth_crud as crud
from fastapi import Depends
from datetime import time
from typing import Optional

router = APIRouter(tags=["flight"])


#list flight (working)
@router.get("/", response_model=list[schemas.FlightRead])
async def get_flights(skip:int=0, limit: int=10,db= Depends(get_db)):
    return cruds.list_flights(db=db, skip=skip, limit=limit )

#get flight (working)
@router.get("/my/{flight_id}", response_model=schemas.FlightRead)
async def get_flight(flight_id : int ,db= Depends(get_db)):
    return cruds.get_flight(db=db, flight_id=flight_id )


#search_flights (working)
@router.get("/search/{airline_id}", response_model=list[schemas.FlightRead])
async def search_flight(airline_id: Optional[int]= None,departuretime: Optional[time]= None, arrivaltime: Optional[time]= None, arrivalairport_id: Optional[int]= None, departureairport_id: Optional[int]= None, db= Depends(get_db)):
    return cruds.search_flights(db=db,
                                airline_id= airline_id, 
                                departureairport_id=departureairport_id,
                                departuretime=departuretime,
                                arrivaltime=arrivaltime, 
                                arrivalairport_id=arrivalairport_id)



#create (working)
@router.post("/", response_model=schemas.FlightRead)
async def post_flights(flight: schemas.FlightCreate,db= Depends(get_db)):
    return crud.create_flight(db=db, flight= flight)

#update (working)
@router.put("/{flights_id}", response_model=schemas.FlightRead)
async def put_flights(flights_id: int, updated_flight: schemas.FlightUpdate,db= Depends(get_db) ):
    return crud.update_flight(db=db,flights_id=flights_id, updated_flight=updated_flight)

#delete 

@router.delete("/{flight_id}", response_model=schemas.FlightDelete)
async def delete_flights(flights_id: int,db= Depends(get_db)):
    success= crud.delete_flight(db=db, flights_id= flights_id)
    return {"status": success}

