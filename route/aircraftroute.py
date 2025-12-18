from fastapi import APIRouter
from sqlalchemy.orm import Session
from fapigetdb import get_db
import fapipydantic_schema as schemas
import fastapi_crud_func as cruds
import auth.auth_crud as crud
from fastapi import Depends


router = APIRouter(tags=["Aircrafts"])

#get all aircrafts (working)
@router.get("/", response_model=list[schemas.AircraftRead])
async def get_aircrafts(skip: int = 0, limit: int = 10,db= Depends(get_db)):
    return crud.get_all_aircraft(db=db, skip=skip, limit=limit)



#get single aircraft (working)
@router.get("/aircraft/my/{aircraft_id}", response_model=schemas.AircraftRead)
async def get_aircraft(aircraft_id: int, db = Depends(get_db)):
    return cruds.get_single_aircraft(aircraft_id=aircraft_id, db= db)


#create (working)
@router.post("/", response_model=schemas.AircraftRead)
async def post_aircrafts(aircraft: schemas.AircraftCreate,db= Depends(get_db)):
    return crud.create_aircraft(db=db, aircraft= aircraft)

#update (working)
@router.put("/{aircraft_id}", response_model=schemas.AircraftRead)
async def put_aircrafts(aircraft_id: int, updated_aircraft: schemas.AircraftUpdate,db= Depends(get_db) ):
    return crud.update_aircraft(db=db,aircraft_id=aircraft_id, updated_aircraft=updated_aircraft)

#delete

@router.delete("/{aircraft_id}", response_model=schemas.AirCraftDelete)
async def delete_aircrafts(aircraft_id: int,db= Depends(get_db)):
    success = crud.delete_aircraft(db, aircraft_id)
    return {"status": success}


