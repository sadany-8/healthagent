# backend/app/api/routes/userfile.py
from fastapi import APIRouter, File, UploadFile
from backend.app.core.containerDI import ContainerDI
import logging

logger = logging
router = APIRouter()
Container = ContainerDI()

@router.post("/uploadfiles")
async def upload_file(file: UploadFile = File(...)):
    try:
        content = await file.read()
        presenter = Container.presenter["upload_presenter"]
        result = presenter.handle_upload(file.filename, content)
        return result
    except Exception as e:
        logger.exception(f"Error in /uploadfiles: {e}")
        return {"status": False, "error": str(e)}
