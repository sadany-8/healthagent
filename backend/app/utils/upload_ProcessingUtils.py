import os
import re
from typing import List, Optional, Dict
import easyocr
import fitz
from pdfminer.high_level import extract_text as pdfminer_extract_text
from docx import Document
import sqlite3
import faiss
import numpy as np
from backend.app.core.config import Settings
import datetime


class UploadProcessExtract:

    settings = Settings()

    reader = easyocr.Reader(["ar", "en"])


    @staticmethod
    def extract_text_from_pdf(path: str) -> str:
        try:
            text = pdfminer_extract_text(path)
            return text.strip()
        except Exception:
            return ""

    @staticmethod
    def extract_text_from_docx(path: str) -> str:
        doc = Document(path)
        text = "\n".join([para.text for para in doc.paragraphs])
        return text.strip()

    @staticmethod
    def extract_from_image(path: str) -> str:
        result = UploadProcessExtract.reader.readtext(path, detail=0)
        return "\n".join(result).strip()

    @staticmethod
    def is_page_image(page) -> bool:
        text = page.get_text().strip()
        return len(text) < 5

    @staticmethod
    def extract_from_pdf_ocr(path: str) -> str:
        doc = fitz.open(path)
        all_text = ""

        for page in doc:
            pix = page.get_pixmap()
            temp_path = "temp_page.png"
            pix.save(temp_path)

            page_text = UploadProcessExtract.extract_from_image(temp_path)
            all_text += page_text + "\n"

            if os.path.exists(temp_path):
                os.remove(temp_path)

        return all_text.strip()

    @staticmethod
    def extract_auto(path: str) -> str:
        ext = path.lower()

        if ext.endswith((".png", ".jpg", ".jpeg", ".webp", ".bmp", ".tiff")):
            return UploadProcessExtract.extract_from_image(path)

        if ext.endswith(".pdf"):
            text = UploadProcessExtract.extract_text_from_pdf(path)
            if text and len(text.strip()) > 10:
                return text
            return UploadProcessExtract.extract_from_pdf_ocr(path)

        if ext.endswith(".docx"):
            return UploadProcessExtract.extract_text_from_docx(path)

        return "Error ❌"

    @staticmethod
    def clean_text(text: str) -> str:
        text = re.sub(r'\s+', ' ', text)
        text = re.sub(r'[^A-Za-z0-9\u0600-\u06FF.,;:!? ]+', '', text)
        return text.strip()

    @staticmethod
    def chunk_text(text: str, chunk_size: int = 500, overlap: int = 100) -> List[str]:
        chunks = []
        start = 0
        text_length = len(text)

        while start < text_length:
            end = min(start + chunk_size, text_length)
            chunks.append(text[start:end])
            start += chunk_size - overlap

        return chunks

    @staticmethod
    def process_file(path: str, chunk_size: int = 1000, overlap: int = 100) -> List[str]:
        text = UploadProcessExtract.extract_auto(path)
        cleaned_text = UploadProcessExtract.clean_text(text)
        chunks = UploadProcessExtract.chunk_text(cleaned_text, chunk_size, overlap)
        return chunks


    @staticmethod
    def save_chunks(chunks: List[str], file_id: int, db_path="chunks.db", embedding_dim=1536):
        conn = sqlite3.connect(db_path)
        cur = conn.cursor()
        cur.execute("""
            CREATE TABLE IF NOT EXISTS chunks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                file_id INTEGER,
                chunk_text TEXT
            )
        """)
        conn.commit()

        index = faiss.IndexFlatL2(embedding_dim)
        embeddings_list = []

        for chunk in chunks:
            embedding = np.random.rand(embedding_dim).astype('float32')
            embeddings_list.append(embedding)

            cur.execute("INSERT INTO chunks (file_id, chunk_text) VALUES (?, ?)", (file_id, chunk))

        conn.commit()
        conn.close()

        embeddings_np = np.array(embeddings_list).astype('float32')
        index.add(embeddings_np)

        print(f"Done {len(chunks)} ")
        return index


    @staticmethod
    def is_file_valid(filename: str) -> bool:
        allowed_extensions = UploadProcessExtract.settings.ALLOWED_FILE_EXTENSIONS
        _, ext = os.path.splitext(filename)
        return ext.lower().lstrip('.') in allowed_extensions

    @staticmethod
    def is_file_size_valid_bytes(file_content: bytes) -> bool:
        max_size_mb = UploadProcessExtract.settings.MAX_FILE_SIZE_MB
        file_size_mb = len(file_content) / (1024 * 1024)
        return file_size_mb <= max_size_mb

    @staticmethod
    def save_file(save_path: str, content: bytes) -> None:
        try:
            os.makedirs(os.path.dirname(save_path), exist_ok=True)
            with open(save_path, "wb") as f:
                f.write(content)
        except Exception as e:
            raise Exception(f"Failed to save file at {save_path}: {str(e)}")
