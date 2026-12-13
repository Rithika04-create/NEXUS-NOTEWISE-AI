import pymupdf as fitz
from typing import List, Dict


class PDFProcessor:

    def __init__(self, pdf_path):
        self.pdf_path = pdf_path

    def extract_text(self):
        documents = []

        pdf = fitz.open(self.pdf_path)

        for page_number, page in enumerate(pdf, start=1):

            text = page.get_text("text").strip()

            if text:
                documents.append({
                    "page": page_number,
                    "text": text
                })

        pdf.close()

        return documents

    def create_chunks(self, documents, chunk_size=500, overlap=100):
        chunks = []

        for document in documents:

            words = document["text"].split()

            start = 0

            while start < len(words):

                end = start + chunk_size

                chunk_text = " ".join(words[start:end])

                if chunk_text.strip():
                    chunks.append({
                        "page": document["page"],
                        "text": chunk_text
                    })

                start += chunk_size - overlap

        return chunks