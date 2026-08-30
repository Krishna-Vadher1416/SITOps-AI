from fastapi.testclient import TestClient

from app.api.main import app


print("=" * 70)
print("AUDIT API TEST")
print("=" * 70)


client = TestClient(app)


response = client.get("/api/audit")


print("\nHTTP Status:")
print(response.status_code)


print("\nResponse:")
print(response.json())


assert response.status_code == 200

data = response.json()

assert "count" in data
assert "logs" in data


print("\nAudit API test passed successfully.")