from backend.database.base import Base
from sqlalchemy import Column, Integer, String, LargeBinary

class InputFile(Base):
    __tablename__ = "userfile"

    file_id = Column(Integer, primary_key=True, index=True,unique=True)
    file_name = Column(String, nullable=False)
    file_path = Column(String, nullable=False)
