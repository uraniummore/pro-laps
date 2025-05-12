from sqlalchemy import select
from domain.models import Vehicle
from infrastructure.sqlalchemy.models import DBVehicle
from infrastructure.sqlalchemy.connection import get_session


class VehicleRepository:
    def get_vehicle(self, id: int) -> Vehicle:
        with get_session() as session:
            statement = select(DBVehicle).where(DBVehicle.id == id)
            db_vehicle = session.execute(statement).scalar_one_or_none()

            return Vehicle(
                id=db_vehicle.id,
                model=db_vehicle.model,
                vin=db_vehicle.vin,
                make=db_vehicle.make,
                year=db_vehicle.year,
                color=db_vehicle.color,
            )
