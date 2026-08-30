from fastapi import APIRouter, HTTPException

from app.tools.inventory_tool import get_asset
from app.api.schemas.asset import AssetResponse


router = APIRouter(
    prefix="/api/assets",
    tags=["Assets"]
)


@router.get(
    "/{asset_id}",
    response_model=AssetResponse
)
def get_asset_by_id(asset_id: str):
    asset = get_asset(asset_id)

    if "error" in asset:
        raise HTTPException(
            status_code=404,
            detail=asset["error"]
        )

    return asset