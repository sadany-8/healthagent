from backend.schemas.questionModel import QuestionRequest, QuestionResponse
from backend.app.utils.logging import logger


class QuestionService:
    def __init__(self, rag_engine):
        self.rag_engine = rag_engine

    def answer_question(self, request: QuestionRequest) -> QuestionResponse:
        try:
            question = request.question.strip()
            if not question:
                return QuestionResponse(
                    status=False,
                    message="Question is empty"
                )

            result = self.rag_engine.ask(question=question)

            if not result or "answer" not in result:
                return QuestionResponse(
                    status=False,
                    message="No answer generated"
                )

            return QuestionResponse(
                status=True,
                answer=result["answer"],
                sources=result.get("sources", [])
            )

        except Exception as e:
            logger.exception("Failed to answer question")
            return QuestionResponse(
                status=False,
                message="Failed to process question"
            )
