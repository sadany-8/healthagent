from fastapi import FastAPI
from backend.schemas.uploadFileModel import UploadRequest
from backend.app.RAG.rag_pipeline import rag_query_user_file
from backend.app.Services.uploadFileUser_service import UploadService

app = FastAPI()
file_service = rag_query_user_file(file_utils=UploadService(), default_dir="user_files")

@app.post("/upload_and_process")
async def upload_file(request: UploadRequest):
    return file_service.upload_and_process(request)

@app.post("/ask_user_files")
async def ask_user_files(payload: dict):
    question = payload.get("question", "")
    answer = rag_query_user_file(question)
    return {"answer": answer}
