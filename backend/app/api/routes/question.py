from fastapi import APIRouter
from backend.schemas.questionModel import QuestionRequest, QuestionResponse
from backend.app.core.containerDI import ContainerDI

router = APIRouter(prefix="/api/question", tags=["Question"])
container = ContainerDI()


@router.post("/ask", response_model=QuestionResponse)
async def ask_question(request: QuestionRequest):
    service = container.services["question_service"]
    return service.answer_question(request)