from sqlalchemy import select
from domain.models import Vehicle
from infrastructure.sqlalchemy.models import DBVehicle
from infrastructure.sqlalchemy.connection import get_session


class VehicleRepository:
    def get_vehicle(self, id: int) -> Vehicle | None:
        with get_session() as session:
            statement = select(DBVehicle).where(DBVehicle.id == id)
            db_vehicle = session.execute(statement).scalar_one_or_none()

            return self._to_entity(db_vehicle) if db_vehicle else None

    def create_vehicle(self, vehicle: Vehicle) -> Vehicle:
        with get_session() as session:
            db_vehicle = self._to_db_model(vehicle)

            session.add(db_vehicle)
            session.commit()
            session.refresh(db_vehicle)

            return self._to_entity(db_vehicle)

    def update_vehicle(self, id: int, vehicle: Vehicle) -> Vehicle:
        with get_session() as session:
            statement = select(DBVehicle).where(DBVehicle.id == id)
            db_vehicle = session.execute(statement).scalar_one_or_none()

            if not db_vehicle:
                raise ValueError("Vehicle not found")
            
            for field, value in vehicle.__dict__.items():
                if value is not None and field != "id":
                    setattr(db_vehicle, field, value)

            session.commit()
            session.refresh(db_vehicle)

            return self._to_entity(db_vehicle)

    def _to_entity(self, db_vehicle: DBVehicle) -> Vehicle:
        return Vehicle(
            id=db_vehicle.id,
            model=db_vehicle.model,
            vin=db_vehicle.vin,
            make=db_vehicle.make,
            year=db_vehicle.year,
            color=db_vehicle.color,
            odometer=db_vehicle.odometer,
        )

    def _to_db_model(self, vehicle: Vehicle) -> DBVehicle:
        return DBVehicle(
            model=vehicle.model,
            vin=vehicle.vin,
            make=vehicle.make,
            year=vehicle.year,
            color=vehicle.color,
            odometer=vehicle.odometer,
        )
