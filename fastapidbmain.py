from fastapi import FastAPI
from route import airlineroute, airportroute, aircraftroute, flightroute, passengerroute, bookingroute
from auth import auth_routes 

app= FastAPI()

app.include_router(airlineroute.router, prefix="/airlines", tags=["Airlines"])
app.include_router(airportroute.router, prefix="/airports", tags=["Airports"])
app.include_router(aircraftroute.router, prefix="/aircrafts", tags=["Aircrafts"])
app.include_router(flightroute.router, prefix="/flights", tags=["Flights"])
app.include_router(passengerroute.router, prefix="/passengers", tags=["Passengers"])
app.include_router(bookingroute.router, prefix="/bookings", tags=["Bookings"])
app.include_router(auth_routes.router, prefix="/user", tags=["Users"])


@app.get("/")
async def root():
    return {"message":"Welcome To Jet Set Go Api.🚀"}

