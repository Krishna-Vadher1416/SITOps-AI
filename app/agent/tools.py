from langchain_core.tools import tool

from app.tools.policy_tool import search_policies
from app.tools.incident_tool import get_incident
from app.tools.inventory_tool import get_asset
from app.tools.workflow_tool import generate_incident_response
from app.tools.rag_tool import rag_search

@tool
def policy_search(query: str) -> str:
    """
    Search approved enterprise policies.

    Use this tool when the user asks about company
    policies, procedures, approvals, governance,
    procurement, incidents, suppliers, or other
    documented enterprise rules.
    """

    return search_policies(query)


@tool
def incident_lookup(incident_id: str) -> dict:
    """
    Retrieve details about an operational incident
    using its incident ID.
    """

    return get_incident(incident_id)


@tool
def inventory_lookup(asset_id: str) -> dict:
    """
    Retrieve details about an infrastructure asset
    using its asset ID.
    """

    return get_asset(asset_id)


@tool
def incident_response_workflow(incident_id: str) -> dict:
    """
    Generate a structured incident response plan using
    incident information and approved enterprise policies.

    Use this tool when the user asks what actions should
    be taken for an incident or asks for an incident
    response plan.
    """

    return generate_incident_response(incident_id)


TOOLS = [
    policy_search,
    incident_lookup,
    inventory_lookup,
    incident_response_workflow,
    rag_search,
]