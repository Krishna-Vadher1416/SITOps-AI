from app.tools.incident_tool import get_incident
from app.tools.policy_tool import search_policies


def generate_incident_response(incident_id: str) -> dict:
    """
    Generate a structured incident response plan using
    operational incident data and approved enterprise policies.
    """

    incident = get_incident(incident_id)

    if "error" in incident:
        return {
            "incident_id": incident_id,
            "status": "not_found",
            "message": incident["error"],
        }

    severity = incident.get("severity", "").lower()
    status = incident.get("status", "").lower()
    service = incident.get("service", "")

    # Determine response priority
    if severity in ["critical", "high"]:
        priority = "Immediate"
    elif severity == "medium":
        priority = "High"
    else:
        priority = "Normal"

    # Base operational response
    actions = [
        "Acknowledge the incident",
        "Identify the affected service and scope",
        "Assign an incident owner",
        "Document investigation findings",
    ]

    # Severity-specific actions
    if severity == "critical":
        actions.extend(
            [
                "Escalate to the appropriate operations leadership",
                "Assess business continuity impact",
                "Begin immediate mitigation",
                "Maintain an incident timeline",
            ]
        )

    elif severity == "high":
        actions.extend(
            [
                "Escalate to the responsible operations team",
                "Begin mitigation and monitor service impact",
                "Document all remediation actions",
            ]
        )

    elif severity == "medium":
        actions.extend(
            [
                "Investigate the root cause",
                "Monitor the affected service",
            ]
        )

    else:
        actions.extend(
            [
                "Investigate during normal operational workflow",
                "Monitor for recurrence",
            ]
        )

    # Resolution / closure
    if "resolved" in status or "closed" in status:
        actions.append(
            "Verify service stability and document final resolution"
        )
    else:
        actions.append(
            "Verify service recovery before closing the incident"
        )

    # Retrieve relevant operational policy
    policy_query = (
        f"incident response procedure for a "
        f"{severity} severity incident affecting {service}"
    )

    policy_information = search_policies(policy_query)

    return {
        "incident_id": incident.get("incident_id"),
        "title": incident.get("title"),
        "severity": incident.get("severity"),
        "status": incident.get("status"),
        "service": service,
        "priority": priority,
        "response_actions": actions,
        "policy_information": policy_information,
    }