from pathlib import Path

from langchain_community.vectorstores import FAISS

from app.llm.model import embeddings
from app.rag.ingestion import (
    load_markdown_documents,
    split_documents,
)


# Project paths
BASE_DIR = Path(__file__).resolve().parents[2]
VECTOR_STORE_DIR = BASE_DIR / "data" / "vector_store"


def build_vector_store() -> FAISS:
    """
    Load enterprise documents, split them into chunks,
    create embeddings, and store them in FAISS.
    """

    documents = load_markdown_documents()

    chunks = split_documents(documents)

    vector_store = FAISS.from_documents(
        documents=chunks,
        embedding=embeddings,
    )

    VECTOR_STORE_DIR.mkdir(
        parents=True,
        exist_ok=True,
    )

    vector_store.save_local(
        str(VECTOR_STORE_DIR)
    )

    return vector_store