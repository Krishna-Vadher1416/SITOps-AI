from app.llm.model import llm


response = llm.invoke(
    "Explain what RAG is in two sentences."
)

print(response.content)