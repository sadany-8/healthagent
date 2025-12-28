from langchain_community.llms import Ollama
from backend.app.utils.logging import logger

class LLMClient:
    def __init__(self, model_name="mistral", temperature=0.2):
        try:
            self.model_name = model_name
            self.temperature = temperature
            self.llm = Ollama(model=self.model_name, temperature=self.temperature)
        except Exception as e:
            logger.exception(f"Failed to initialize LLM: {e}")
            raise

    def generate(self, question: str, context: list[str]):
        try:
            context_text = "\n".join([doc["text"] if isinstance(doc, dict) else str(doc) for doc in context])
            prompt = f"Answer the question based on the context below:\n\nContext:\n{context_text}\n\nQuestion: {question}\nAnswer:"

            response = self.llm(prompt)
            return response
        except Exception as e:
            logger.exception(f"LLM generation failed: {e}")
            return "❌ Failed to generate answer"
