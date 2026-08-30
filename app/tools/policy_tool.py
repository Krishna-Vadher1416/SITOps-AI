from app.rag.retriever import retrieve_documents


def search_policies(query: str) -> str:
    """
    Search approved enterprise policies and return
    the most relevant policy information.
    """

    documents = retrieve_documents(
        query,
        k=4,
    )

    if not documents:
        return "No relevant enterprise policy information was found."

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