from langchain_chroma import Chroma

from app.config import CHROMA_DIR
from app.embeddings.embedding_manager import get_embedding_model


COLLECTION_NAME = "college_knowledge"


def get_vector_store():
    embeddings = get_embedding_model()

    vector_store = Chroma(
        collection_name=COLLECTION_NAME,
        embedding_function=embeddings,
        persist_directory=CHROMA_DIR
    )

    return vector_store


def add_documents(documents):
    vector_store = get_vector_store()

    if documents:
        vector_store.add_documents(documents)

    return vector_store


def get_document_count():
    vector_store = get_vector_store()

    return vector_store._collection.count()


def clear_vector_store():
    """
    Safely clear all existing records using their IDs.
    Compatible with ChromaDB versions that reject where={}.
    """

    vector_store = get_vector_store()

    collection = vector_store._collection

    existing_ids = collection.get(include=[])["ids"]

    if existing_ids:
        collection.delete(ids=existing_ids)

    print(f"Cleared {len(existing_ids)} existing chunks.")

    return True