from pathlib import Path
import re
from typing import List
from langchain.text_splitter import RecursiveCharacterTextSplitter
from pypdf import PdfReader
from backend.app.utils.logging import logger


class MultiPDFProcessor:
    def __init__(self, chunk_size: int = 1000, chunk_overlap: int = 200):
        self.splitter = RecursiveCharacterTextSplitter(
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap
        )

    def _extract_text(self, pdf_path: Path) -> str:
        reader = PdfReader(pdf_path)
        pages_text = []

        for page in reader.pages:
            text = page.extract_text()
            if text:
                pages_text.append(text)

        return "\n".join(pages_text)

    def _clean_text(self, text: str) -> str:
        text = re.sub(r"\s+", " ", text)
        text = re.sub(r"Page\s+\d+", "", text, flags=re.IGNORECASE)
        text = re.sub(r"(copyright|all rights reserved).*", "", text, flags=re.IGNORECASE)
        text = re.sub(r"[•◦▪■►]", " ", text)
        return text.strip()

    def process(self, pdf_path: str) -> List[str]:
        path = Path(pdf_path)

        if not path.exists() or path.suffix.lower() != ".pdf":
            logger.warning(f"Invalid PDF: {pdf_path}")
            return []

        raw_text = self._extract_text(path)
        cleaned_text = self._clean_text(raw_text)

        if not cleaned_text:
            return []

        chunks = self.splitter.split_text(cleaned_text)
        logger.info(f"{path.name} → {len(chunks)} chunks")

        return chunks
