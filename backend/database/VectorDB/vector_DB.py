import chromadb
from langchain_community.vectorstores import Chroma
from backend.app.RAG.embedding import get_embeddings
from langchain.text_splitter import RecursiveCharacterTextSplitter
import os

DB_PATH = "/mnt/f/AI/AiAgent/AIHealthAgent/healthagent/backend/database/VectorDB/vector_db_data"

def create_vector_db(text: str):
    os.makedirs(DB_PATH, exist_ok=True)

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=100
    )

    chunks = text_splitter.split_text(text)
    embeddings = get_embeddings()

    db = Chroma.from_texts(
        chunks,
        embedding=embeddings,
        persist_directory=DB_PATH
    )

    db.persist()
    return db


def load_vector_db():
    embeddings = get_embeddings()

    db = Chroma(
        persist_directory=DB_PATH,
        embedding_function=embeddings
    )

    return db
