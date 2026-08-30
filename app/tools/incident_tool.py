import json
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parents[2]
INCIDENT_FILE = BASE_DIR / "data" / "incidents.json"


def get_incident(incident_id: str) -> dict:
    """
    Retrieve an operational incident by incident ID.
    """

    with open(
        INCIDENT_FILE,
        "r",
        encoding="utf-8",
    ) as file:
        incidents = json.load(file)

    for incident in incidents:
        if incident["incident_id"].lower() == incident_id.lower():
            return incident

    return {
        "error": f"Incident {incident_id} was not found."
    }