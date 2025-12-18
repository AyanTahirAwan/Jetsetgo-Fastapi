from sqlalchemy import Column, Integer, String,Boolean, Date, Time, DateTime, ForeignKey, func
from sqlalchemy.orm import relationship
from fastapidb import Base
from sqlalchemy import UniqueConstraint

class Airline(Base):
    __tablename__= "airlines"
    id= Column(Integer, primary_key=True, autoincrement= True,index=True)
    name=Column(String(50), index=True, nullable= False, unique=True)
    country= Column(String(50), index=True)

    aircrafts= relationship("Aircraft", back_populates="airline")
    flights= relationship("Flight", back_populates="airline")
    user_id= Column(Integer, ForeignKey("users.id"))
    user=relationship("User",back_populates="airlines")
    
    __table_args__ = (
        UniqueConstraint("name", "country", name="uq_airline"),
    ) 

class Aircraft(Base):
    __tablename__= "aircrafts"

    id= Column(Integer, primary_key=True, autoincrement= True,index=True)
    model=Column(String(50), index=True)
    country= Column(String(50), index=True)
    capacity=Column(Integer,index=True)
    
    airline_id= Column(Integer,ForeignKey("airlines.id"))
    airline=relationship("Airline", back_populates="aircrafts")
    __table_args__ = (
        UniqueConstraint("model", "airline_id", name="uq_aircraft"),
    ) 

class Airport(Base):
    __tablename__= "airports"
    id= Column(Integer, primary_key=True,autoincrement= True, index=True)
    name=Column(String(50), nullable= False,index=True, unique=True)
    city=Column(String(50), index=True)
    country= Column(String(50), index=True)

    departures=relationship("Flight", back_populates="departure_airport",foreign_keys="[Flight.departure_airport_id]")
    arrivals=relationship("Flight", back_populates="arrival_airport",foreign_keys="[Flight.arrival_airport_id]")

class Flight(Base):
    __tablename__= "flights"
    id= Column(Integer, primary_key=True, autoincrement= True, index=True)
    arrival_time=Column(Time, index=True)
    departure_time=Column(Time, index=True)

    airline_id=Column(Integer,ForeignKey("airlines.id"))
    airline=relationship("Airline", back_populates="flights")

    departure_airport_id=Column(Integer,ForeignKey("airports.id"))
    departure_airport=relationship("Airport", back_populates="departures", foreign_keys=[departure_airport_id])
    
    arrival_airport_id=Column(Integer,ForeignKey("airports.id"))
    arrival_airport=relationship("Airport", back_populates="arrivals", foreign_keys=[arrival_airport_id])

    bookings=relationship("Booking", back_populates="flight")
   
    ___table_args__ = (
        UniqueConstraint("airline_id", "departure_airport_id", "arrival_airport_id", "departure_time", name="uq_flight"),
    )

class Passenger(Base):
    __tablename__= "passengers"
    id= Column(Integer, primary_key=True, autoincrement= True, index=True)
    name=Column(String(50), index=True)
    country= Column(String(50), index=True)
    passport=Column(String(50), index=True,unique=True)
    
    bookings=relationship("Booking", back_populates="passenger", foreign_keys="Booking.passenger_id")

    __table_args__ = (
        UniqueConstraint("passport", "country", name="uq_passport_country"),
    )
class Booking(Base):
    __tablename__= "bookings"
    id= Column(Integer, primary_key=True, autoincrement= True, index=True)
    booking_date=Column(Date,index=True)
    status= Column(String(50), index=True)
    country= Column(String(50), index=True)

    passenger_id= Column(Integer, ForeignKey("passengers.id"))
    passenger=relationship("Passenger", back_populates="bookings", cascade="all, delete-orphan",single_parent= True, foreign_keys=[passenger_id])

    flight_id=Column(Integer, ForeignKey("flights.id"))
    flight=relationship("Flight", back_populates="bookings", foreign_keys=[flight_id])

    

    user_id= Column(Integer, ForeignKey("users.id"))
    user= relationship("User", back_populates="bookings")

    __table_args__ = (
        UniqueConstraint("flight_id", "passenger_id", name="uq_booking"),
    )
class User(Base):
    __tablename__= "users"
    id= Column(Integer, primary_key=True, autoincrement= True, index=True)
    username=Column(String(50), index=True, nullable=False, unique=True)
    password_hash=Column(String(50), nullable=False)
    email=Column(String(50), nullable=False, unique=True)
    is_admin=Column(Boolean,default=False)
    created_at=Column(DateTime(timezone=True),server_default=func.now())
    
    bookings= relationship("Booking", back_populates="user")
    airlines= relationship("Airline", back_populates="user")