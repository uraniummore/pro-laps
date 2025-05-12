from fastapi import FastAPI
from domain.services import VehicleService
from infrastructure.sqlalchemy.repositories import VehicleRepository
from app.schemas.vehicle import VehicleGet


app = FastAPI()


@app.get("/vehicles/{vehicle_id}", response_model=VehicleGet)
def get_vehicle(vehicle_id: int):
    vehicle_repository = VehicleRepository()
    vehicle_service = VehicleService(repo=vehicle_repository)

    return vehicle_service.get_vehicle(vehicle_id)
