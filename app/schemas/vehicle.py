from typing import Optional
from pydantic import BaseModel

class VehicleGet(BaseModel):
    id: int
    make: str
    model: str
    year: int
    vin: str
    color: Optional[str] = None
