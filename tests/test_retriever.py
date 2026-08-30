from app.rag.retriever import retrieve_documents


query = "Who approves a purchase worth INR 35,000?"

print(f"Query: {query}")
print("\nRetrieved documents:\n")


results = retrieve_documents(
    query,
    k=4,
)


for index, document in enumerate(results, start=1):
    print(f"--- Result {index} ---")
    print(f"Source: {document.metadata['source']}")
    print(document.page_content)
    print()