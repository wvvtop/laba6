from sqlalchemy import MetaData, create_engine
from sqlalchemy.orm import Session
from models import Base
import os
# from models import Base


DATABASE_PATH = os.getenv("DATABASE_PATH", "app.db")
DATABASE_URL = f"sqlite:///./{DATABASE_PATH}"

engine = create_engine(
    DATABASE_URL,
    echo=False,
)


def create_db_and_tables():
    base_metadata: MetaData = Base.metadata
    base_metadata.create_all(engine)


def get_session():
    with Session(engine) as session:
        yield session
    