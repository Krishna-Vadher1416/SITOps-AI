from types import SimpleNamespace

from app.api.routes.chat import extract_agent_metadata


print("=" * 70)
print("AGENT OBSERVABILITY TEST")
print("=" * 70)


# --------------------------------------------------
# Fake tool-call message
# --------------------------------------------------

tool_message = SimpleNamespace(
    tool_calls=[
        {
            "name": "incident_lookup",
        },
        {
            "name": "policy_search",
        },
    ],
    content="",
)


# --------------------------------------------------
# Fake RAG result message
# --------------------------------------------------

rag_message = SimpleNamespace(
    tool_calls=[],
    content=(
        "[Source: incident_management.md]\n"
        "Critical incidents require immediate "
        "investigation and escalation."
    ),
)


# --------------------------------------------------
# Run extraction
# --------------------------------------------------

tools_used, sources = extract_agent_metadata(
    [
        tool_message,
        rag_message,
    ]
)


print()
print("Tools Used:")
print(tools_used)

print()
print("Sources:")
print(sources)


# --------------------------------------------------
# Assertions
# --------------------------------------------------

assert "incident_lookup" in tools_used
assert "policy_search" in tools_used

assert (
    "[Source: incident_management.md]"
    in sources
)


print()
print("OBSERVABILITY TEST PASSED")