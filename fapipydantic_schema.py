from pydantic import BaseModel
from typing import Optional
from datetime import date, time, datetime



class AirlineBase(BaseModel):
    name: str
    country: Optional[str] = None


class AirlineCreate(AirlineBase):
    pass

class AirlineDelete(BaseModel):
    status: bool

class AirlineRead(AirlineBase):
    id : int

    class Config:
        orm_mode= True        

class AirlineUpdate(BaseModel):
    name: Optional[str] = None
    country: Optional[str] = None


class AircraftBase(BaseModel):
    
    model: str
    country: Optional[str] = None
    capacity: Optional[int] = None


class AircraftCreate(AircraftBase):
    
    airline_id: int

class AircraftRead(AircraftBase):
    id : int
    airline: AirlineRead
    class Config:
        orm_mode= True        

class AircraftUpdate(BaseModel):
    
    model: Optional[str] = None
    country: Optional[str] = None
    capacity: Optional[int] = None
    airline_id: Optional[int] = None


class AirCraftDelete(BaseModel):
    status: bool

class AirportBase(BaseModel):
    
    name: str
    city: Optional[str] = None
    country: Optional[str] = None


class AirportCreate(AirportBase):
    pass

class AirportRead(AirportBase):
    id : int

    class Config:
        orm_mode= True        

class AirportUpdate(BaseModel):
    
    name: Optional[str] = None
    city: Optional[str] = None
    country: Optional[str] = None


class AirportDelete(BaseModel):
    status: bool

class FlightBase(BaseModel):
    
    arrival_time: time
    departure_time: time


class FlightCreate(FlightBase):

    airline_id: int
    departure_airport_id: int
    arrival_airport_id: int

class FlightRead(FlightBase):
    
    id : int
    airline: AirlineRead
    departure_airport: AirportRead
    arrival_airport: AirportRead

    class Config:
        orm_mode= True        

class FlightUpdate(BaseModel):
    
    arrival_time: Optional[time] = None
    departure_time: Optional[time] = None
    airline_id: Optional[int] = None
    departure_airport_id: Optional[int] = None
    arrival_airport_id: Optional[int] = None


class FlightDelete(BaseModel):
    status: bool

class PassengerBase(BaseModel):
    
    name: str
    country: Optional[str] = None
    passport: str
class PassengerCreate(PassengerBase):
    pass

class PassengerRead(PassengerBase):
    id : int

    class Config:
        orm_mode= True

class PassengerUpdate(BaseModel):
    
    name: Optional[str] = None
    country: Optional[str] = None
    passport: Optional[str] = None

class PassengerDelete(BaseModel):
    status: bool

class BookingBase(BaseModel):
    
    booking_date: date
    status: Optional[str] = None
    country: Optional[str] = None

class BookingCreate(BookingBase):
    passenger_id:int
    flight_id:int

class BookingRead(BookingBase):

    id : int
    passenger: PassengerRead
    flight: FlightRead
    class Config:
        orm_mode= True        

class BookingUpdate(BaseModel):
    
    booking_date: Optional[date] = None
    status: Optional[str] = None
    country: Optional[str] = None
    passenger_id: Optional[int] = None
    flight_id: Optional[int] = None


class BookingDelete(BaseModel):
    status: bool

class UserBase(BaseModel):
    username : str
    email    : str
    is_admin : Optional[bool] = None
    created_at : datetime

class UserCreate(UserBase):
    password : str

class UserRead(UserBase):
    id: int
    is_admin: Optional[bool] = None
    class config:
        orm_mode = True

class UserLogin(UserBase):
    username: str
    password: str

class UserUpdate(UserBase):
    username : Optional[str] = None
    email    : Optional[str] = None
    password: Optional[str] = None
    is_admin : Optional[bool] = None
    
class UserDelete(UserBase):
    id : int

class Token(BaseModel):
    access_token: str
    token_type: str
