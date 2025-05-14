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

    def create_vehicle(self, vehicle: Vehicle) -> Vehicle:
        """
        Create a new vehicle.

        Args:
            Vehicle: The vehicle domain entity to create.

        Returns:
            Vehicle: The created vehicle domain entity. Now with an id.
        """
        ...

    def update_vehicle(self, id: int, vehicle: Vehicle) -> Vehicle:
        """
        Update a vehicle.

        Args:
            id: The unique identifier to find the vehicle to update.
            vehicle: The vehicle domain entity to update.

        Returns:
            Vehicle: The updated vehicle domain entity.

        Raises:
            ValueError: If the vehicle is not found.
        """
        ...
