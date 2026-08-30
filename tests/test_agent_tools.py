from app.agent.tools import (
    incident_lookup,
    inventory_lookup,
    policy_search,
    incident_response_workflow,
)


print("=" * 70)
print("TEST 1: INCIDENT LOOKUP")
print("=" * 70)

result = incident_lookup.invoke(
    {
        "incident_id": "INC-1001"
    }
)

print(result)


print("\n" + "=" * 70)
print("TEST 2: INVENTORY LOOKUP")
print("=" * 70)

result = inventory_lookup.invoke(
    {
        "asset_id": "SRV-204"
    }
)

print(result)


print("\n" + "=" * 70)
print("TEST 3: POLICY SEARCH")
print("=" * 70)

result = policy_search.invoke(
    {
        "query": "What is the response procedure for a critical incident?"
    }
)

print(result)


print("\n" + "=" * 70)
print("TEST 4: INCIDENT RESPONSE WORKFLOW")
print("=" * 70)

result = incident_response_workflow.invoke(
    {
        "incident_id": "INC-1001"
    }
)

print(result)