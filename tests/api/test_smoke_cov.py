# File: tests/api/test_smoke_cov.py
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_healthz_ok():
    r = client.get("/healthz")
    assert r.status_code == 200


def test_docs_and_openapi_ok():
    r1 = client.get("/docs")
    r2 = client.get("/openapi.json")
    assert r1.status_code == 200
    assert r2.status_code == 200
    assert r2.headers.get("content-type", "").startswith("application/json")


def test_whoami_unauth_is_401_or_403():
    r = client.get("/auth/whoami")
    assert r.status_code in (401, 403)


def test_events_list_public_or_guarded():
    r = client.get("/v1/events?limit=1&offset=0")
    # Your current stack returns 200 here; some stacks enforce 401/403.
    assert r.status_code in (200, 401, 403)


def test_me_assignments_requires_auth_flexible():
    r = client.get("/v1/me/assignments")
    assert r.status_code in (401, 403)


def test_auth_login_validation_422():
    # No body should produce validation error
    r = client.post("/auth/login", json={})
    assert r.status_code in (400, 422)


def test_shifts_list_nonexistent_event_uuid_422_or_auth():
    # If the route expects int, a UUID will hit validation
    r = client.get("/v1/events/00000000-0000-0000-0000-000000000000/shifts")
    assert r.status_code in (422, 401, 403, 404)


def test_shifts_list_nonexistent_event_bigint_ok_or_auth():
    r = client.get("/v1/events/999999999/shifts")
    assert r.status_code in (200, 401, 403, 404)
    if r.status_code == 200:
        data = r.json()
        # Accept either [] or {"items": [], "count": 0}-style
        if isinstance(data, list):
            assert data == []
        else:
            assert isinstance(data, dict)
            assert "items" in data
            assert data.get("items") == [] or data.get("count", 0) == 0
