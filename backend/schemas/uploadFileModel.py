from typing import Optional
from pydantic import BaseModel
from datetime import datetime


class UploadRequest(BaseModel):
    filename: str
    content: bytes

class UploadResponce(BaseModel):
    status: bool
    message: str
    file_path: Optional[str] = None

class FileMetadata(BaseModel):
    id: Optional[int] = None
    filename: str
    extension: str
    size: int
    path: str
    status: str = "Pending"
    chunks: Optional[int] = None
    created_at: datetime = datetime.utcnow()
