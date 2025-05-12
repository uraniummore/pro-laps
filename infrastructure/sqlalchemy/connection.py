from typing import Generator
from contextlib import contextmanager
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session

from infrastructure.sqlalchemy.models import BaseModel

engine = create_engine("sqlite:///./vehicles.db")
BaseModel.metadata.create_all(engine)
SessionFactory = sessionmaker(engine)


@contextmanager
def get_session() -> Generator[Session, None, None]:
    session = SessionFactory()

    try:
        yield session
    finally:
        session.close()
