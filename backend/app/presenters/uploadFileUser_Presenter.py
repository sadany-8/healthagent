from typing import Optional
from backend.schemas.uploadFileModel import UploadRequest, UploadResponce
from backend.app.utils.logging import logger


class UploadPresenter:

    def __init__(self, view, service):
        self.view = view
        self.service = service

    def handle_upload(self, filename: str, content: bytes, save_path: Optional[str] = None) -> UploadResponce:
        request = UploadRequest(
            filename=filename,
            content=content,
            save_path=save_path
        )

        try:
            result: UploadResponce = self.service.upload_file(request)

        except Exception as e:
            logger.exception(f"Exception during uploading {filename}: {e}")
            return self.view.show_error(f"Exception occurred: {e}")

        if result.status:
            logger.info(f"File uploaded successfully: {filename}")
            return self.view.show_success(result.message)
        else:
            logger.warning(f"File upload failed: {filename} - {result.message}")
            return self.view.show_error(result.message)
