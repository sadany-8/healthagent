class UploadView:
    def show_success(self, message: str):
        return {
            "status": True,
            "message": message
        }

    def show_error(self, message: str):
        return {
            "status": False,
            "message": message
        }
