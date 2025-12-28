from sqlalchemy.orm import sessionmaker, declarative_base, relationship
from backend.database.connection import engine
from sqlalchemy import MetaData

Base = declarative_base()

Base.metadata.create_all(engine)
