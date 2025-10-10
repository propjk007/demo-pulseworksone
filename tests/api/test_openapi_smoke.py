# tests/api/test_openapi_smoke.py
from fastapi.testclient import TestClient
from app.main import app


def test_openapi_loads():
    client = TestClient(app)
    res = client.get("/openapi.json")
    assert res.status_code == 200
    spec = res.json()
    assert "paths" in spec
    assert "/healthz" in spec["paths"]
