from backend.app.Services.uploadFileUser_service import UploadService
from backend.app.Services.question_service import QuestionService
from backend.app.core.config import Settings
from backend.app.presenters.uploadFileUser_Presenter import UploadPresenter
from backend.app.presenters.convertFileToText_Presenter import FilePresenter
from backend.app.views.convertFilesToText_View import ConvertView
from backend.app.views.uploadrequest_View import UploadView
from backend.schemas.uploadFileModel import UploadResponce, UploadRequest
from backend.schemas.convertFilesToText_Model import RequestFilesToText, ResponseFilesToText
from backend.app.utils.upload_ProcessingUtils import UploadProcessExtract
from backend.app.RAG.rag_pipeline import RAGEngine
from backend.app.RAG.VectorRetriever import VectorRetriever
from backend.app.RAG.llms import LLMClient
from backend.app.RAG.rag_pipeline import RAGEngine

retriever = VectorRetriever()
llms = LLMClient(temperature=0.2)

rag_engine = RAGEngine(retriever, llms)

class ContainerDI:
    def __init__(self):
        self.settings = Settings()
        self.rag_engine = RAGEngine(
                retriever=retriever,
                llm=llms
        )

        # Services
        self.service = {
            "upload_service": UploadService(
                file_utils=UploadProcessExtract,
                default_dir=self.settings.DEFAULT_UPLOAD_DIR,
            ),
            "question_service": QuestionService(
                rag_engine=self.rag_engine
            )
        }

        # Schemas (Models)
        self.model = {
            "upload_request": UploadRequest,
            "upload_response": UploadResponce,
            "request_files_to_text": RequestFilesToText,
            "response_files_to_text": ResponseFilesToText
        }

        # Views
        self.view = {
            "upload_view": UploadView(),
            "convert_file_to_text_view": ConvertView()
        }

        # Presenters
        self.presenter = {
            "upload_presenter": UploadPresenter(
                view=self.view["upload_view"],
                service=self.service["upload_service"]
            )
        }
