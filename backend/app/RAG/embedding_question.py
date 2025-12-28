from langchain.embeddings import HuggingFaceEmbeddings

_embedding_model = None

def get_embedding(text: str) -> list[float]:
    global _embedding_model

    if _embedding_model is None:
        _embedding_model = HuggingFaceEmbeddings(
            model_name="sentence-transformers/all-MiniLM-L6-v2"
        )

    return _embedding_model.embed_query(text)
