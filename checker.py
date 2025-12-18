from sqlalchemy import inspect
from fastapimodel import Airline, Base
from fastapidb import engine

inspector = inspect(engine)
print(inspector.get_columns("airlines"))
