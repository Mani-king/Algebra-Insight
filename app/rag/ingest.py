from app.loaders.pdf_loader import load_all_documents
from app.loaders.text_splitter import split_documents

from app.vectorstore.chroma_manager import (
    add_documents,
    clear_vector_store,
    get_document_count
)


def ingest_documents():

    print("\n========== ALGEBRA INSIGHT INGESTION ==========\n")

    print("1. Loading knowledge documents...")

    documents = load_all_documents()

    if not documents:
        print("No PDF or TXT documents found.")
        return 0

    print(f"Loaded {len(documents)} documents/pages.")

    print("\n2. Splitting documents into chunks...")

    chunks = split_documents(documents)

    print(f"Created {len(chunks)} chunks.")

    if not chunks:
        print("No chunks generated.")
        return 0

    print("\n3. Clearing previous knowledge base...")

    clear_vector_store()

    print("\n4. Storing new embeddings in ChromaDB...")

    add_documents(chunks)

    count = get_document_count()

    print("\n========== INGESTION COMPLETE ==========")
    print(f"Documents/pages loaded: {len(documents)}")
    print(f"Chunks generated: {len(chunks)}")
    print(f"Chunks stored in ChromaDB: {count}")

    return count