from app.rag.ingestion import (
    load_markdown_documents,
    split_documents,
)


documents = load_markdown_documents()

print(f"Documents loaded: {len(documents)}")

for document in documents:
    print(f"- {document.metadata['source']}")


chunks = split_documents(documents)

print(f"\nTotal chunks created: {len(chunks)}")

print("\nFirst 5 chunks:\n")

for index, chunk in enumerate(chunks[:5], start=1):
    print(f"--- Chunk {index} ---")
    print(f"Source: {chunk.metadata['source']}")
    print(chunk.page_content[:500])
    print()