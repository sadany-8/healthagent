from langchain.text_splitter import RecursiveCharacterTextSplitter


class MedicalPDFPipeline:
    def __init__(self, loader, processor, vector_db):
        self.loader = loader
        self.processor = processor
        self.vector_db = vector_db

    def run(self, base_path: str, files: list[str]):
        pdf_paths = self.loader.load(base_path, files)
        splitter= RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
        for path in pdf_paths:
            text = self.processor.process(path)
            chunks = splitter.split_text(text)
            self.vector_db.add(chunks)
