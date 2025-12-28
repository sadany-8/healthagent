# backend/schemas/questionModel.py
from pydantic import BaseModel

class QuestionRequest(BaseModel):
    question: str
    session_id: str | None = None

class QuestionResponse(BaseModel):
    status: bool
    answer: str | None = None
    sources: list[str] | None = None
    message: str | None = None
