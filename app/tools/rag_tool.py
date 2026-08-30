from langchain_core.tools import tool

from app.rag.retriever import retrieve_documents


@tool
def rag_search(query: str) -> str:
    """
    Search the approved enterprise knowledge base using
    semantic similarity retrieval.

    Use this tool when the user asks a general enterprise
    knowledge question that requires information from
    company documents.
    """

    documents = retrieve_documents(
        query,
        k=4,
    )

    if not documents:
        return (
            "No relevant enterprise knowledge could be "
            "retrieved for this query."
        )

    results = []

    for document in documents:

        source = document.metadata.get(
            "source",
            "Unknown source",
        )

        results.append(
            f"[Source: {source}]\n"
            f"{document.page_content}"
        )

    return "\n\n---\n\n".join(results)