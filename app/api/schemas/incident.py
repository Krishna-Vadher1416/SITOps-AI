from pydantic import BaseModel


class IncidentResponse(BaseModel):
    incident_id: str
    title: str
    severity: str
    status: str
    service: str
    owner: str
    description: str