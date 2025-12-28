from backend.schemas.questionModel import QuestionRequest

class QuestionPresenter:
    def __init__(self, view, service):
        self.view = view
        self.service = service

    def handle_question(self, question: str):
        request = QuestionRequest(question=question)

        response = self.service.answer_question(request)

        if response.status:
            return self.view.show_answer(
                response.answer,
                response.sources
            )

        return self.view.show_error(response.message)
