from fastapi import FastAPI
from domain.services import VehicleService
from infrastructure.sqlalchemy.repositories import VehicleRepository
from app.schemas.vehicle import VehicleCreate, VehicleGet, VehicleUpdate


app = FastAPI()


@app.get("/vehicles/{vehicle_id}", response_model=VehicleGet)
def get_vehicle(vehicle_id: int):
    vehicle_repository = VehicleRepository()
    vehicle_service = VehicleService(repo=vehicle_repository)

    return vehicle_service.get_vehicle(vehicle_id)


@app.post("/vehicles", response_model=VehicleGet)
def create_vehicle(vehicle: VehicleCreate):
    vehicle_repository = VehicleRepository()
    vehicle_service = VehicleService(repo=vehicle_repository)

    return vehicle_service.create_vehicle(vehicle)


@app.put("/vehicles/{vehicle_id}", response_model=VehicleGet)
def update_vehicle(vehicle_id: int, vehicle: VehicleUpdate):
    vehicle_repository = VehicleRepository()
    vehicle_service = VehicleService(repo=vehicle_repository)

    print(vehicle_id)

    return vehicle_service.update_vehicle(vehicle_id, vehicle)
