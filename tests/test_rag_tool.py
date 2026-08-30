from app.tools.rag_tool import rag_search


print("=" * 70)
print("RAG TOOL TEST")
print("=" * 70)


query = "What is the escalation procedure for a critical incident?"

print()
print("QUERY:")
print(query)

print()
print("RETRIEVED INFORMATION:")
print()

result = rag_search.invoke(
    {
        "query": query
    }
)

print(result)


assert result
assert isinstance(result, str)
assert "[Source:" in result

print()
print("=" * 70)
print("RAG TOOL TEST PASSED SUCCESSFULLY.")
print("=" * 70)