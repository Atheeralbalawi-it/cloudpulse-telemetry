from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_health_endpoint():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "operational"

def test_unauthorized_telemetry():
    response = client.post("/api/v1/telemetry", json={"node": "test-node", "cpu": 50, "memory": 50})
    assert response.status_code == 401

def test_authorized_critical_alert():
    headers = {"x-api-key": "tuwaiq-cloud-2026"}
    response = client.post("/api/v1/telemetry", json={"node": "gcp-prod-99", "cpu": 92.5, "memory": 60.0}, headers=headers)
    assert response.status_code == 200
    assert response.json()["data"]["status"] == "CRITICAL_ALERT"
