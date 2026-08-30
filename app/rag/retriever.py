from pathlib import Path

from langchain_community.vectorstores import FAISS

from app.llm.model import embeddings


# Project paths
BASE_DIR = Path(__file__).resolve().parents[2]
VECTOR_STORE_DIR = BASE_DIR / "data" / "vector_store"


def load_vector_store() -> FAISS:
    """
    Load the previously created FAISS vector store.
    """

    vector_store = FAISS.load_local(
        str(VECTOR_STORE_DIR),
        embeddings,
        allow_dangerous_deserialization=True,
    )

    return vector_store


def retrieve_documents(
    query: str,
    k: int = 4,
):
    """
    Retrieve the most relevant document chunks
    for a given user query.
    """

    vector_store = load_vector_store()

    results = vector_store.similarity_search(
        query,
        k=k,
    )

    return results