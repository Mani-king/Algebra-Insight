import os

from app.vectorstore.chroma_manager import get_vector_store
from app.config import TOP_K, DOCUMENTS_DIR


def get_retriever():

    vector_store = get_vector_store()

    # Only retrieve from the dedicated algebra learning documents.
    algebra_files = [
        "algebra_fundamentals.txt",
        "algebra_worked_examples.txt",
        "common_misconceptions.txt"
    ]

    algebra_sources = [
        os.path.join(DOCUMENTS_DIR, filename)
        for filename in algebra_files
    ]

    retriever = vector_store.as_retriever(
        search_type="similarity",
        search_kwargs={
            "k": TOP_K,
            "filter": {
                "$or": [
                    {"source": source}
                    for source in algebra_sources
                ]
            }
        }
    )

    return retriever


def retrieve_documents(question: str):

    retriever = get_retriever()

    documents = retriever.invoke(question)

    return documents