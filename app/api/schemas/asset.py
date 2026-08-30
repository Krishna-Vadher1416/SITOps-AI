from pydantic import BaseModel


class AssetResponse(BaseModel):
    asset_id: str
    asset_type: str
    status: str
    location: str
    owner: str
    criticality: str