from fastapi import FastAPI
from auth import auth_routes 

app = FastAPI()

app.include_router(auth_routes.router, prefix="/user", tags=["Users"])