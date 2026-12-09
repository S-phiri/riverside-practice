from fastapi.testclient import TestClient

from app import app

client = TestClient(app)


def test_export_requires_login():
    response = client.get("/admin/export")
    assert response.status_code == 401


def test_export_rejects_wrong_password(monkeypatch):
    monkeypatch.setenv("ADMIN_USER", "admin")
    monkeypatch.setenv("ADMIN_PASSWORD", "test-password")
    response = client.get("/admin/export", auth=("admin", "wrong-password"))
    assert response.status_code == 401


def test_export_works_for_admin_without_id_numbers(monkeypatch):
    monkeypatch.setenv("ADMIN_USER", "admin")
    monkeypatch.setenv("ADMIN_PASSWORD", "test-password")
    response = client.get("/admin/export", auth=("admin", "test-password"))
    assert response.status_code == 200
    assert len(response.json()["members"]) == 300
    assert "FAKE-" not in response.text


def test_delete_requires_login():
    response = client.post("/admin/tools/1/delete")
    assert response.status_code == 401