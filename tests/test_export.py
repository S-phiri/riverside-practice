from fastapi.testclient import TestClient
from app import app

client = TestClient(app)

def test_export():
    response = client.get("/admin/export")
    assert response.status_code == 401
    