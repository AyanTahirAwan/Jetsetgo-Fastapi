from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from jose import jwt, JWTError
from sqlalchemy.orm import Session
from fapigetdb import get_db
import fastapimodel as models
import fapipydantic_schema as schemas
from auth.utils import ALGORITHM, SECRET_KEY
from auth.utils import hash_password,verify_password, create_access_token


oauth2_scheme = OAuth2PasswordBearer(tokenUrl= "auth/login")

#Dependency → Exception → Decode → Extract → Validate → DB check → Return user

def get_current_user(token: str= Depends(oauth2_scheme), db: Session = Depends(get_db)):
    credentials_exception= HTTPException(
        status_code= status.HTTP_401_UNAUTHORIZED,
        detail="Invalid Credentials.",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        user_id : int = payload.get("sub")

        if user_id is None:
            raise credentials_exception
        user = db.query(models.User).filter(models.User.id == user_id).first()
        if user is None:
            raise credentials_exception
        
    except jwt.PyJWTError:
        raise credentials_exception
    return user

def require_admin(current_user: models.User = Depends(get_current_user)):
    if not current_user.is_admin:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail= "Admins only.")
    return current_user

#---------------------Users---------------------

def get_user(db:Session, skip = 0 , limit = 10, admin = Depends(require_admin)):
    return db.query(models.User).offset(skip).limit(limit).all()
     

def create_user(db:Session, user: schemas.UserCreate):
    db_user= db.query(models.User).filter(models.User.username == user).first()
    
    if db_user:
        raise HTTPException(status_code=400, detail= "Username already taken.")

    hashed_pw= hash_password(user.password)
    new_user= models.User(username=user.username, 
                          email=user.email, 
                          hashed_password= hashed_pw)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

def update_User(db:Session, user_id: int, updated_user: schemas.UserUpdate, current_user: models.User = Depends(get_current_user)):
    user= db.query(models.User).filter(models.User.id== user_id).first()
    if user.id != current_user.id:
        raise HTTPException(status_code=404, detail="User not found." )
    else:
        if not user:
            return None
        
        updated= updated_user.model_dump(exclude_unset=True)

        for key, values in updated.items():
            setattr(user,key, values)
        db.commit()
        db.refresh(user)
        return user

def delete_User(db:Session, user_id: int, current_user: models.User = Depends(get_current_user)):
    user= db.query(models.User).filter(models.User.id == user_id).first()
    if user.id != current_user.id:
            raise HTTPException(status_code=404, detail="User not found." )
    else:
        if user:
            db.delete(user)
            db.commit()
            return True
        return False

def login_user(db:Session, user: schemas.UserLogin):
    db_user= db.query(models.User).filter(models.User.username == user).first()

    if not db_user:
        raise HTTPException(status_code=400, detail= "Username or password is incorrect.")

    if not verify_password(user.password, db_user.hash_password):
        raise HTTPException(status_code=400, detail= "Invalid Credentials.")

    access_token=create_access_token(data={"sub": db_user.username,"is_admin": db_user.is_admin})

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }


#---------------------Airline---------------------


def get_airline(db: Session, airline_id: int, admin: models.User= Depends(require_admin)):
    return db.query(models.Airline).filter(models.Airline.id == airline_id).first()

def create_airline(db: Session, airline: schemas.AirlineCreate, admin: models.User = Depends(require_admin)):
    db_airline= models.Airline(name= airline.name, country= airline.country)
    db.add(db_airline)
    db.commit()
    db.refresh(db_airline)
    return db_airline

def delete_airline(db:Session, airline_id: int, admin: models.User = Depends(require_admin)):
    airline= db.query(models.Airline).filter(models.Airline.id == airline_id).first()
    if airline:
        db.delete(airline)
        db.commit()
        return {"status": True}
    return {"status": False}

def update_airline(db:Session, airline_id: int, updated_airline: schemas.AirlineUpdate, admin: models.User = Depends(require_admin)):
    airline= db.query(models.Airline).filter(models.Airline.id == airline_id).first()

    if not airline:
        return None
    
    updated= updated_airline.model_dump(exclude_unset= True)

    for key,value in updated.items():
        setattr(airline,key,value)

    db.commit()
    db.refresh(airline)
    return airline


def get_all_airlines(db: Session, skip: int = 0, limit: int = 10, admin: models.User= Depends(get_current_user)):
    return db.query(models.Airline).offset(skip).limit(limit).all()


#---------------------Airport---------------------


def create_airport(db:Session, airport: schemas.AirportCreate, admin: models.User = Depends(require_admin)):
    db_aiports= models.Airport(name= airport.name,city= airport.city, country =airport.country)
    db.add(db_aiports)
    db.commit()
    db.refresh(db_aiports)
    return db_aiports

def delete_airport(db:Session, airport_id: int, admin: models.User = Depends(require_admin)):
    airport= db.query(models.Airport).filter(models.Airport.id == airport_id).first()
    if airport:
        db.delete(airport)
        db.commit()
        return {"status": True}
    return {"status": False}


def update_airport(db:Session, airport_id: int, updated_airport: schemas.AirportUpdate, admin: models.User = Depends(require_admin)):
    airport= db.query(models.Airport).filter(models.Airport.id == airport_id).first()

    if not airport:
        return None
    
    updated= updated_airport.model_dump(exclude_unset= True)

    for key, values in updated.items():
        setattr(airport,key,values)

    db.commit()
    db.refresh(airport)
    return airport

def get_all_airports(db: Session, skip: int = 0, limit: int = 10, admin: models.User= Depends(get_current_user)):
    return db.query(models.Airport).offset(skip).limit(limit).all()
#---------------------Aircraft---------------------

def create_aircraft(db:Session, aircraft: schemas.AircraftCreate, admin: models.User = Depends(require_admin)):
    db_aircrafts= models.Aircraft(capacity= aircraft.capacity, 
                                  model= aircraft.model, 
                                  country= aircraft.country,
                                  airline_id= aircraft.airline_id)
    db.add(db_aircrafts)
    db.commit()
    db.refresh(db_aircrafts)
    return db_aircrafts

def delete_aircraft(db: Session, aircraft_id : int, admin: models.User = Depends(require_admin)):
    aircraft= db.query(models.Aircraft).filter(models.Aircraft.id== aircraft_id).first()
    if aircraft:
        db.delete(aircraft)
        db.commit()
        return {"status": True}
    return {"status": False}

def update_aircraft(db:Session,aircraft_id: int, updated_aircraft: schemas.AircraftUpdate, admin: models.User = Depends(require_admin)):
    aircraft= db.query(models.Aircraft).filter(models.Aircraft.id == aircraft_id).first()

    if not aircraft:
        return None
    
    updated= updated_aircraft.model_dump(exclude_unset=True)

    for key, value in updated.items():
        setattr(aircraft,key,value)

    db.commit()
    db.refresh(aircraft)
    return aircraft

def get_all_aircraft(db: Session, skip: int = 0, limit: int = 10, admin: models.User= Depends(get_current_user)):
    return db.query(models.Aircraft).offset(skip).limit(limit).all()


#---------------------Flights---------------------

def create_flight(db: Session, flight: schemas.FlightCreate, admin: models.User = Depends(require_admin)):
    db_flights= models.Flight(arrival_time= flight.arrival_time,
                              departure_time= flight.departure_time,
                              airline_id= flight.airline_id,
                              departure_airport_id= flight.departure_airport_id,
                              arrival_airport_id= flight.arrival_airport_id)
    db.add(db_flights)
    db.commit()
    db.refresh(db_flights)
    return db_flights

def delete_flight(db: Session, flights_id : int, admin: models.User = Depends(require_admin)):
    flight= db.query(models.Flight).filter(models.Flight.id== flights_id).first()
    if flight:                                  
        db.delete(flight)
        db.commit()
        return {"status": True}
    return {"status": False}

def update_flight(db:Session, flights_id: int, updated_flight: schemas.FlightUpdate, admin: models.User = Depends(require_admin)):
    flight= db.query(models.Flight).filter(models.Flight.id == flights_id).first()

    if not flight:
        return None
    
    updated= updated_flight.model_dump(exclude_unset=True)
    for key, values in updated.items():
        setattr(flight,key,values)
    db.commit()
    db.refresh(flight)
    return flight

#---------------------Passenger---------------------

def get_passenger(db:Session, skip: int =0, limit: int = 10, admin: models.User = Depends(require_admin)):
    return db.query(models.Passenger).offset(skip).limit(limit).all()


#---------------------Bookings---------------------

def get_bookings(db:Session, skip: int=0, limit: int=10, admin: models.User = Depends(require_admin) ):
    return db.query(models.Booking).offset(skip).limit(limit).all()

def delete_booking(db: Session, bookings_id : int, admin: models.User = Depends(require_admin)):
    booking= db.query(models.Booking).filter(models.Booking.id == bookings_id).first()
    if booking:
        db.delete(booking)
        db.commit()
        return {"status": True}
    return {"status": False}

def update_booking(db:Session, bookings_id: int, updated_booking: schemas.BookingUpdate, admin: models.User = Depends(require_admin)):
    booking= db.query(models.Booking).filter(models.Booking.id== bookings_id).first()

    if not booking:
        raise HTTPException(status_code=404, detail= "Booking not found.")
    
    updated= updated_booking.model_dump(exclude_unset=True)

    for key, values in updated.items():
        setattr(booking,key, values)
    db.commit()
    db.refresh(booking)
    return booking
