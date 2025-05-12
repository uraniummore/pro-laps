from infrastructure.sqlalchemy.repositories import VehicleRepository

repo = VehicleRepository()

print(repo.get_vehicle(1))
