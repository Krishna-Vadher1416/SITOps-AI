from app.llm.model import llm
from app.rag.retriever import retrieve_documents


SYSTEM_PROMPT = """
You are SITOps AI, an enterprise operations assistant.

Your job is to answer questions using only the
enterprise knowledge provided in the context.

Rules:

1. Use only the provided context.
2. Do not invent or assume information.
3. If the answer cannot be verified from the context,
   clearly say that the information could not be verified.
4. Give concise and practical answers.
5. Mention the source document when appropriate.
"""


def build_context(documents) -> str:
    """
    Combine retrieved document chunks into a single context.
    """

    context_parts = []

    for document in documents:
        source = document.metadata.get(
            "source",
            "Unknown source",
        )

        context_parts.append(
            f"[Source: {source}]\n"
            f"{document.page_content}"
        )

    return "\n\n---\n\n".join(context_parts)


def answer_question(
    question: str,
    k: int = 4,
):
    """
    Retrieve relevant enterprise knowledge and
    generate a grounded answer using Gemini.
    """

    documents = retrieve_documents(
        question,
        k=k,
    )

    context = build_context(documents)

    prompt = f"""
{SYSTEM_PROMPT}

CONTEXT:
====================
{context}
====================

QUESTION:
{question}

ANSWER:
"""

    response = llm.invoke(prompt)

    answer = response.content

    # Gemini may return structured content blocks
    # instead of a plain string.
    if isinstance(answer, list):
        text_parts = []

        for block in answer:
            if isinstance(block, dict):
                text = block.get("text")

                if text:
                    text_parts.append(text)

        answer = "\n".join(text_parts)

    return {
        "answer": answer,
        "sources": [
            document.metadata.get(
                "source",
                "Unknown source",
            )
            for document in documents
        ],
        "documents": documents,
    }