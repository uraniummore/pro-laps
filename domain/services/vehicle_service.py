from domain.models import Vehicle
from domain.repositories import VehicleRepository


class VehicleService:
    def __init__(self, repo: VehicleRepository):
        self.repo = repo

    def get_vehicle(self, id: int) -> Vehicle:
        return self.repo.get_vehicle(id)

    def create_vehicle(self, vehicle: Vehicle) -> Vehicle:
        return self.repo.create_vehicle(vehicle)

    def update_vehicle(self, id: int, vehicle: Vehicle) -> Vehicle:
        return self.repo.update_vehicle(id, vehicle)
