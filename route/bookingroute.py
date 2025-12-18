from fastapi import APIRouter
from fapigetdb import get_db
import fapipydantic_schema as schemas
import fastapi_crud_func as cruds
import auth.auth_crud as crud
from fastapi import Depends


router = APIRouter(tags=["Booking"])

#get all bookings
@router.get("/", response_model=list[schemas.BookingRead])
async def get_bookings(skip: int = 0, limit: int = 10,db= Depends(get_db)):
    return crud.get_bookings(db=db, skip=skip, limit=limit)

#get_user_bookings
@router.get("/my/{booking_id}", response_model= schemas.BookingRead)
async def get_user_bookings(booking_id: int, db = Depends(get_db)):
    return cruds.get_my_booking(booking_id=booking_id,db= db)

#get_all_user_bookings
@router.get("/all/my/", response_model= schemas.BookingRead)
async def get_all_user_bookings(skip:int=0, limit: int = 10, db=Depends(get_db)):
    return cruds.get_all_my_bookings(skip=skip, limit=limit, db=db)

#update_for_user
@router.put("my/{bookings_id}", response_model= schemas.BookingUpdate)
async def update_for_user(bookings_id: int, data: schemas.BookingUpdate, db = Depends(get_db)):
    return cruds.update_my_booking(bookings_id=bookings_id, data=data, db=db)

#cancel_user_booking
@router.delete("my/{bookings_id}", response_model= schemas.BookingDelete)
async def cancel_user_booking(bookings_id: int, db= Depends(get_db)):
    success= cruds.cancel_my_booking(bookings_id=bookings_id, db=db)
    return { "status" : success }


#update
@router.put("/admin/{bookings_id}", response_model=schemas.BookingRead)
async def put_bookings(bookings_id: int, updated_booking: schemas.BookingUpdate,db= Depends(get_db) ):
    return crud.update_booking(db=db,bookings_id=bookings_id, updated_booking=updated_booking)

#delete

@router.delete("/admin/{bookings_id}", response_model=schemas.BookingDelete)
async def delete_bookings(bookings_id: int,db= Depends(get_db)):
    success= crud.delete_booking(db=db, bookings_id= bookings_id)
    return {"status":success}
  
#create
@router.post("/", response_model=schemas.BookingRead)
async def post_bookings(booking: schemas.BookingCreate,db= Depends(get_db)):
    return cruds.create_booking(db=db, booking= booking)

