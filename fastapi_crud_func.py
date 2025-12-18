from sqlalchemy.orm import Session
from datetime import time
from fastapi import Depends, HTTPException, status
import fastapimodel as models
import fapipydantic_schema as schemas
from auth.auth_crud import get_current_user

#---------------------Airline---------------------
def list_airline(db: Session, skip: int = 0, limit: int = 10, current_user: models.User= Depends(get_current_user)):
    return db.query(models.Airline).offset(skip).limit(limit).all()
    

def get_my_airline(db:Session , airline_id: int, current_user: models.User= Depends(get_current_user)):
    airline= db.query(models.Airline).filter(models.Airline.id == airline_id, models.Airline.user_id == current_user.id).first()
    if not airline :
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail= f"Airline with id {airline_id} not found.")
        
    return airline




#---------------------Airport---------------------



def get_airport(db: Session, airport_id: int, current_user: models.User= Depends(get_current_user)):
    return db.query(models.Airport).filter(models.Airport.id == airport_id).first()


#---------------------Aircraft---------------------

def get_single_aircraft(db:Session,aircraft_id: int, current_user: models.User= Depends(get_current_user)):
    return db.query(models.Aircraft).filter(models.Aircraft.id == aircraft_id).first()




#---------------------Flights---------------------

def get_flight(db:Session,flight_id: int, current_user: models.User= Depends(get_current_user)):
    return db.query(models.Flight).filter(models.Flight.id == flight_id).first()

def list_flights(db:Session, skip:int=0, limit: int=10, current_user: models.User= Depends(get_current_user)):
    return db.query(models.Flight).offset(skip).limit(limit).all()

def search_flights(db:Session,
                   airline_id: int, 
                   departuretime: time, 
                   arrivaltime: time, 
                   arrivalairport_id: int, 
                   departureairport_id: int ,current_user: models.User= Depends(get_current_user)):
    query= db.query(models.Flight)
    if airline_id is not None:
        query = query.filter(models.Flight.airline_id == airline_id)
    if departureairport_id:
        query= query.filter(models.Flight.departure_airport_id == departureairport_id)    
    if arrivalairport_id: 
        query= query.filter(models.Flight.arrival_airport_id == arrivalairport_id)
    if arrivaltime:
        query= query.filter(models.Flight.arrival_time == arrivaltime)
    if departuretime:
        query= query.filter(models.Flight.departure_time == departuretime)
        
    return query.all()

#---------------------Passenger---------------------


def add_passenger(db: Session, passenger: schemas.PassengerCreate, current_user: models.User= Depends(get_current_user)):
    passenger = models.Passenger(name= passenger.name, country= passenger.country, passport= passenger.passport)
    db.add(passenger)
    db.commit()
    db.refresh(passenger)
    return passenger

def delete_passenger(db: Session, passengers_id : int, current_user: models.User = Depends(get_current_user)):
    passenger= db.query(models.Passenger).join(models.Booking).filter(models.Passenger.id== passengers_id, models.Booking.user_id == current_user.id).first()
    
    if not passenger:
        raise HTTPException(status_code=404, detail="Passenger not found.")
    
    db.delete(passenger)
    db.commit()
    return {"status":True}
    

def update_passenger(db:Session, passenger_id: int, updated_passenger: schemas.PassengerUpdate, current_user: models.User = Depends(get_current_user)):
    passenger= db.query(models.Passenger).filter(models.Passenger.id== passenger_id).first()

    if not passenger:
        return None
    updated= updated_passenger.model_dump(exclude_unset=True)

    for key, values in updated.items():
        setattr(passenger,key, values)
    db.commit()
    db.refresh(passenger)
    return passenger

#---------------------Bookings---------------------


def get_my_booking(db:Session, booking_id: int, current_user: models.User = Depends(get_current_user)):
    return db.query(models.Booking).filter(models.Booking.id == booking_id, models.Booking.user_id == current_user.id).first()

def get_all_my_bookings(db:Session, skip: int=10, limit: int=10, current_user: models.User = Depends(get_current_user) ):
    return db.query(models.Booking).filter(models.Booking.user_id == current_user.id).offset(skip).limit(limit).all()


def create_booking(db:Session, booking: schemas.BookingCreate, current_user: models.User = Depends(get_current_user)):
    db_bookings= models.Booking(booking_date= booking.booking_date,
                                status = booking.status,
                                country= booking.country,
                                flight_id= booking.flight_id,
                                passenger_id= booking.passenger_id,
                                user_id = current_user.id)
    db.add(db_bookings)
    db.commit()
    db.refresh(db_bookings)
    return db_bookings



def update_my_booking(db:Session, bookings_id: int, data: schemas.BookingUpdate, current_user: models.User = Depends(get_current_user)):
    booking= db.query(models.Booking).filter(models.Booking.id== bookings_id, models.Booking.user_id == current_user.id).first()

    if not booking:
        raise HTTPException(status_code=404, detail= "Booking not found.")
    
    updated= data.model_dump(exclude_unset=True)

    for key, values in updated.items():
        setattr(booking,key, values)
    db.commit()
    db.refresh(booking)
    return booking

def cancel_my_booking(db: Session, bookings_id : int, current_user: models.User = Depends(get_current_user)):
    booking= db.query(models.Booking).filter(models.Booking.id == bookings_id, models.Booking.user_id == current_user.id).first()
    if not booking:
        raise HTTPException(status_code=404, detail="Booking not found.")
    db.delete(booking)
    db.commit()
    return {"status": True}
    
