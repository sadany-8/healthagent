from pathlib import Path
import os
from backend.schemas.uploadFileModel import UploadRequest, UploadResponce
from backend.database.models.inputFile import InputFile
from backend.database.connection import SessionLocal
from backend.app.utils.logging import logger


class UploadService:

    def __init__(self, file_utils, default_dir: str):
        self.file_utils = file_utils
        self.default_dir = Path(default_dir)
        self.default_dir.mkdir(parents=True, exist_ok=True)


    def upload_file(self, request: UploadRequest) -> UploadResponce:
        try:
            filename = Path(request.filename).name
            file_path = self.default_dir / filename

            if not self.file_utils.is_file_valid(filename):
                logger.error(f"Invalid file extension: {filename}")
                return UploadResponce(status=False, message="Invalid file extension.")

            chunks = self.file_utils.process_file(str(file_path))
            logger.info(f"File processed successfully: {file_path}")


            session = SessionLocal()
            try:
                file_obj = session.query(InputFile).filter_by(file_name=filename).first()
                if file_obj:
                    file_obj.status = "processed"
                    session.commit()
            finally:
                session.close()

            return UploadResponce(
                status=True,
                message=f"File processed successfully: {file_path}",
                data={"chunks": chunks}
            )

        except Exception as e:
            logger.error(f"Failed to process file: {str(e)}")
            return UploadResponce(status=False, message=f"Failed to process file: {str(e)}")




    def upload_and_process(self, request: UploadRequest) -> UploadResponce:

        upload_resp = self.upload_file(request)
        if not upload_resp.status:
            return upload_resp

        process_resp = self.process_file(request)
        return process_resp
