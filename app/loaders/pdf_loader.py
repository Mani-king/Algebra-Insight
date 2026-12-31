import os

from langchain_community.document_loaders import (
    PyPDFLoader,
    TextLoader
)

from app.config import DOCUMENTS_DIR


def load_pdf(file_path: str):
    """Load a PDF and return LangChain documents."""

    if not os.path.exists(file_path):
        raise FileNotFoundError(f"File not found: {file_path}")

    loader = PyPDFLoader(file_path)
    return loader.load()


def load_text(file_path: str):
    """Load a TXT file and return LangChain documents."""

    if not os.path.exists(file_path):
        raise FileNotFoundError(f"File not found: {file_path}")

    loader = TextLoader(
        file_path,
        encoding="utf-8"
    )

    return loader.load()


def load_all_documents():
    """Load all supported PDF and TXT documents."""

    os.makedirs(DOCUMENTS_DIR, exist_ok=True)

    all_documents = []

    for filename in os.listdir(DOCUMENTS_DIR):

        file_path = os.path.join(DOCUMENTS_DIR, filename)

        if filename.lower().endswith(".pdf"):
            print(f"Loading PDF: {filename}")
            all_documents.extend(load_pdf(file_path))

        elif filename.lower().endswith(".txt"):
            print(f"Loading TXT: {filename}")
            all_documents.extend(load_text(file_path))

    return all_documents


# Backward compatibility with the original function name.
def load_all_pdfs():
    return load_all_documents()