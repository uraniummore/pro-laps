from typing import Optional
from pydantic import BaseModel


class VehicleGet(BaseModel):
    id: int
    make: str
    model: str
    year: int
    vin: str
    odometer: int
    color: Optional[str] = None


class VehicleCreate(BaseModel):
    make: str
    model: str
    year: int
    vin: str
    odometer: int
    color: Optional[str] = None


class VehicleUpdate(VehicleCreate):
    make: Optional[str] = None
    model: Optional[str] = None
    year: Optional[int] = None
    vin: Optional[str] = None
    odometer: Optional[int] = None
    color: Optional[str] = None
