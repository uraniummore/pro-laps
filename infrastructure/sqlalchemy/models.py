from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import DeclarativeBase


class BaseModel(DeclarativeBase):
    pass


class DBVehicle(BaseModel):
    __tablename__ = "vehicles"

    id = Column(Integer, primary_key=True)
    make = Column(String)
    model = Column(String)
    year = Column(Integer)
    vin = Column(String)
    color = Column(String)
    odometer = Column(Integer)
