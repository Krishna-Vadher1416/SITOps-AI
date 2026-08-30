import json
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parents[2]
INVENTORY_FILE = BASE_DIR / "data" / "inventory.json"


def get_asset(asset_id: str) -> dict:
    """
    Retrieve an infrastructure asset by asset ID.
    """

    with open(
        INVENTORY_FILE,
        "r",
        encoding="utf-8",
    ) as file:
        assets = json.load(file)

    for asset in assets:
        if asset["asset_id"].lower() == asset_id.lower():
            return asset

    return {
        "error": f"Asset {asset_id} was not found."
    }