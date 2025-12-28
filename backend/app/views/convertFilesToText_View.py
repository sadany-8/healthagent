class ConvertView:
    def show_success(self, text):
        self.output = {"success": True, "text": text}

    def show_error(self, msg):
        self.output = {"success": False, "message": msg}
