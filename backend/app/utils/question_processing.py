from backend.app.RAG.embedding_question import get_embedding

class QuestionUtils:

    @staticmethod
    def preprocess(question: str) -> str:
        return question.strip().lower()

    @staticmethod
    def to_embedding(question: str) -> list[float]:
        processed_question = QuestionUtils.preprocess(question)
        embedding = get_embedding(processed_question)
        return embedding
