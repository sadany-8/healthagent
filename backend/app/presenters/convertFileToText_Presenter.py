# from backend.app.models.convertFilesToText_Model import RequestFilesToText
from backend.schemas.convertFilesToText_Model import RequestFilesToText,ResponseFilesToText

class FilePresenter:
    pass
    def __init__(self, view, file_service):
        self.view = view
        self.file_service = file_service

    def handle_file_extract(self, filename: str, filepath: str):
        self.logger.info(f"Handling file extract for: {filename} at {filepath}")
        request = RequestFilesToText(filename=filename,
                                 filepath=filepath)
        try:
            result = self.file_service.extract_text(request)
        except Exception as e:
            self.logger.error(f"Error during file text extraction: {e}")
            return self.view.show_error(f"An error occurred: {str(e)}")

        if result.success:
            return self.view.show_success(result.text)
        else:
            return self.view.show_error(result.message)
