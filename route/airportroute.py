from fastapi import APIRouter
from fapigetdb import get_db
import fapipydantic_schema as schemas
import fastapi_crud_func as cruds
import auth.auth_crud as crud
from fastapi import Depends


router = APIRouter(tags=["Airport"])



#list_airports (working)
@router.get("/", response_model= list[schemas.AirlineRead])
async def list_all_airports(skip:int = 0 , limit: int = 10, db= Depends(get_db)):
    return crud.get_all_airports(skip= skip, limit= limit, db = db)

#list specific airport (working)
router.get("/my/{airport_id}", response_model= schemas.AirportRead)
async def get_airport(airport_id : int, db= Depends(get_db)):
    return cruds.get_airport(db=db, airport_id= airport_id)


#create (working)
@router.post("/", response_model=schemas.AirportRead)
async def post_airports(airport: schemas.AirportCreate,db= Depends(get_db)):
    return crud.create_airport(db=db, airport= airport)

#update (working)
@router.put("/{airport_id}", response_model=schemas.AirportRead)
async def put_airports(airport_id: int, updated_airport: schemas.AirportUpdate,db= Depends(get_db) ):
    return crud.update_airport(db=db,airport_id=airport_id, updated_airport=updated_airport)

#delete
@router.delete("/{airport_id}", response_model=schemas.AirportDelete)
async def delete_airports(airport_id: int,db= Depends(get_db)):
    success= crud.delete_airport(db=db, airport_id= airport_id)
    return {"status": success}

