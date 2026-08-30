from app.validation.validator import validate_response


print("=" * 70)
print("SITOps AI RESPONSE VALIDATOR TEST")
print("=" * 70)


# --------------------------------------------------
# TEST 1 — Valid incident response
# --------------------------------------------------

result = validate_response(
    question="Check incident INC-1001 and tell me the response required.",
    answer="INC-1001 is a critical incident requiring immediate response.",
    sources=["[Source: incident_management.md]"],
    tools_used=[
        "incident_lookup",
        "policy_search",
    ],
)

print("\nTEST 1: VALID INCIDENT RESPONSE")
print(result)

assert result["valid"] is True
assert result["errors"] == []


# --------------------------------------------------
# TEST 2 — Policy question without policy tool
# --------------------------------------------------

result = validate_response(
    question="What is the company policy for procurement approval?",
    answer="The approval threshold is defined in company policy.",
    sources=[],
    tools_used=[],
)

print("\nTEST 2: POLICY TOOL WARNING")
print(result)

assert result["valid"] is True
assert len(result["warnings"]) > 0


# --------------------------------------------------
# TEST 3 — Empty answer
# --------------------------------------------------

result = validate_response(
    question="Check INC-1001.",
    answer="",
    sources=[],
    tools_used=[],
)

print("\nTEST 3: EMPTY ANSWER")
print(result)

assert result["valid"] is False
assert len(result["errors"]) > 0


# --------------------------------------------------
# TEST 4 — Invalid source format
# --------------------------------------------------

result = validate_response(
    question="What does the incident policy say?",
    answer="Critical incidents require immediate investigation.",
    sources=["incident_management.md"],
    tools_used=["policy_search"],
)

print("\nTEST 4: INVALID SOURCE FORMAT")
print(result)

assert len(result["warnings"]) > 0


print("\n" + "=" * 70)
print("ALL VALIDATOR TESTS PASSED SUCCESSFULLY.")
print("=" * 70)