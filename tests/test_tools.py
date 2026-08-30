from app.tools.incident_tool import get_incident
from app.tools.inventory_tool import get_asset


print("=" * 60)
print("SITOps AI - TOOL TEST")
print("=" * 60)


print("\nIncident lookup:")
incident = get_incident("INC-1001")
print(incident)


print("\nAsset lookup:")
asset = get_asset("SRV-204")
print(asset)