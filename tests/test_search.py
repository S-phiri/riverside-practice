from fastapi.testclient import TestClient

from app import app

client = TestClient(app)

ATTACK = "zzz%' UNION SELECT id, full_name, id_number FROM members --"


def test_search_cannot_leak_members():
    response = client.get("/tools", params={"q": ATTACK})
    assert response.status_code == 200
    assert "FAKE-" not in response.text


def test_normal_search_still_works():
    response = client.get("/tools", params={"q": "drill"})
    assert response.status_code == 200
    assert "Cordless drill" in response.text