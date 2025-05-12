from dataclasses import dataclass
from typing import Optional


@dataclass
class Vehicle:
    id: int
    make: str
    model: str
    year: int
    vin: str
    color: Optional[str] = None
