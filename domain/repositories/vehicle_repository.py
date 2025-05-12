from typing import Protocol

from domain.models import Vehicle


class VehicleRepository(Protocol):
    """
    Protocol defining the interface for vehicle repository operations.
    """

    def get_vehicle(self, id: int) -> Vehicle:
        """
        Retrieve a vehicle by its unique identifier.

        Args:
            id: Unique identifier for the vehicle
        
        Returns:
            Vehicle: The vehicle domain entity with the given identifier.
        """
        ...
