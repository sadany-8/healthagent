class RAGEngine:
    def __init__(self, retriever, llm):
        self.retriever = retriever
        self.llm = llm

    def ask(self, question: str) -> dict:
        docs = self.retriever.retrieve(question)

        if not docs:
            return {
                "answer": "No relevant information found.",
                "sources": []
            }

        answer = self.llm.generate(
            question=question,
            context=docs
        )

        return {
            "answer": answer,
            "sources": docs
        }
