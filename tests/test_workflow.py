from app.tools.workflow_tool import generate_incident_response


incident_id = "INC-1001"

print("=" * 70)
print("INCIDENT RESPONSE WORKFLOW")
print("=" * 70)

result = generate_incident_response(incident_id)

print("\nIncident:")
print(result["incident_id"])

print("\nTitle:")
print(result["title"])

print("\nSeverity:")
print(result["severity"])

print("\nStatus:")
print(result["status"])

print("\nPriority:")
print(result["priority"])

print("\nService:")
print(result["service"])

print("\nResponse Actions:")

for index, action in enumerate(
    result["response_actions"],
    start=1,
):
    print(f"{index}. {action}")

print("\nPolicy Information:")
print(result["policy_information"])