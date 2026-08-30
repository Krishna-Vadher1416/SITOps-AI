from app.rag.qa import answer_question


question = "Who approves a purchase worth INR 35,000?"

print("=" * 60)
print("SITOps AI - RAG TEST")
print("=" * 60)

print(f"\nQuestion:\n{question}")

result = answer_question(question)

print("\nAnswer:")
print(result["answer"])

print("\nSources:")

for source in result["sources"]:
    print(f"- {source}")