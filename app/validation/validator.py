import re


def validate_response(
    question: str,
    answer: str,
    sources: list[str] | None = None,
    tools_used: list[str] | None = None,
) -> dict:
    """
    Validate an SITOps AI response before returning it
    to the user.

    This validator performs deterministic checks only.
    It does not use an LLM.
    """

    sources = sources or []
    tools_used = tools_used or []

    errors = []
    warnings = []

    # --------------------------------------------------
    # Basic answer validation
    # --------------------------------------------------

    if not answer or not answer.strip():
        errors.append("Agent returned an empty answer.")

    # --------------------------------------------------
    # Detect incident IDs in the question
    # --------------------------------------------------

    incident_ids = re.findall(
        r"\bINC-\d+\b",
        question.upper(),
    )

    if incident_ids:

        requested_incident = incident_ids[0]

        # If an incident was explicitly requested,
        # incident_lookup or workflow should normally
        # have been used.
        incident_tools = {
            "incident_lookup",
            "incident_response_workflow",
        }

        if not incident_tools.intersection(tools_used):
            warnings.append(
                f"Question references {requested_incident}, "
                "but no incident tool was recorded."
            )

    # --------------------------------------------------
    # Policy validation
    # --------------------------------------------------

    policy_keywords = [
        "policy",
        "procedure",
        "approval",
        "approved",
        "governance",
        "compliance",
        "procurement",
    ]

    question_lower = question.lower()

    asks_policy = any(
        keyword in question_lower
        for keyword in policy_keywords
    )

    if asks_policy:

        if "policy_search" not in tools_used:
            warnings.append(
                "Question appears to require policy information, "
                "but policy_search was not recorded."
            )

    # --------------------------------------------------
    # Source validation
    # --------------------------------------------------

    for source in sources:

        if not isinstance(source, str):
            errors.append(
                "Invalid source format detected."
            )

        elif "[Source:" not in source:
            warnings.append(
                f"Source does not follow the expected format: "
                f"{source}"
            )

    # --------------------------------------------------
    # Determine validation status
    # --------------------------------------------------

    valid = len(errors) == 0

    return {
        "valid": valid,
        "errors": errors,
        "warnings": warnings,
    }