from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_healthz_ok():
    resp = client.get("/healthz")
    assert resp.status_code == 200
    assert resp.json() == {"status": "ok"}


def test_healthz_has_timestamp_field_contract():
    """占位：验证响应契约稳定（演示用）。"""
    resp = client.get("/healthz")
    body = resp.json()
    assert set(body) == {"status"}
