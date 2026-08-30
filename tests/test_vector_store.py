from app.rag.vector_store import build_vector_store


print("Building vector store...")

vector_store = build_vector_store()

print("Vector store created successfully.")
print(f"Vector store type: {type(vector_store).__name__}")