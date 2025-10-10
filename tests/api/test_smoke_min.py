# File: tests/api/test_smoke_min.py
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_docs_and_schema_available():
    r1 = client.get("/docs")
    r2 = client.get("/openapi.json")
    assert r1.status_code == 200
    assert r2.status_code == 200
    assert r2.headers.get("content-type", "").startswith("application/json")


def test_whoami_requires_auth_flexible():
    r = client.get("/auth/whoami")
    assert r.status_code in (401, 403)


def test_me_assignments_requires_auth_flexible():
    r = client.get("/v1/me/assignments")
    assert r.status_code in (401, 403)
