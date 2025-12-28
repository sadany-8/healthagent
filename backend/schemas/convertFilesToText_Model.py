from pydantic import BaseModel

class RequestFilesToText(BaseModel):
    file_path: str
    text_output_path: str
    
    
class ResponseFilesToText(BaseModel):
    status: bool
    message: str
    text_output_path: str  
    
