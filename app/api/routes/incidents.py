from fastapi import APIRouter, HTTPException

from app.tools.incident_tool import get_incident
from app.api.schemas.incident import IncidentResponse


router = APIRouter(
    prefix="/api/incidents",
    tags=["Incidents"]
)


@router.get(
    "/{incident_id}",
    response_model=IncidentResponse
)
def get_incident_by_id(incident_id: str):
    incident = get_incident(incident_id)

    if "error" in incident:
        raise HTTPException(
            status_code=404,
            detail=incident["error"]
        )

    return incident