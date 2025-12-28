from langchain_community.vectorstores import Chroma
from langchain.text_splitter import RecursiveCharacterTextSplitter
from backend.app.RAG.embedding import get_embeddings
import os

DB_PATH = "/mnt/f/AI/AiAgent/AIHealthAgent/healthagent/backend/database/VectorDB/vector_db_data"

class VectorRetriever:
    def __init__(self):
        self.db = self.load_vector_db()

    def load_vector_db(self):
        embeddings = get_embeddings()
        if not os.path.exists(DB_PATH):
            os.makedirs(DB_PATH)
        db = Chroma(
            persist_directory=DB_PATH,
            embedding_function=embeddings
        )
        return db

    def retrieve(self, question: str, k: int = 5):
        query_embedding = get_embeddings()(question)
        results = self.db.similarity_search_by_vector(query_embedding, k=k)
        return results
