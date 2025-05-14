from dataclasses import dataclass
from typing import Optional


@dataclass
class Vehicle:
    id: int
    make: str
    model: str
    year: int
    vin: str
    odometer: int
    color: Optional[str] = None
