from fastapi.testclient import TestClient
from main import app
import uuid

client = TestClient(app)


def test_health_is_safe_and_does_not_expose_secrets():
    res = client.get("/api/health")
    assert res.status_code == 200
    body = res.json()
    # must include safe fields
    assert body["service"] == "voice-agent-api"
    assert body["status"] in ("ok", "degraded")
    assert "capabilities" in body
    assert "groq_configured" in body["capabilities"]
    assert "elevenlabs_configured" in body["capabilities"]
    # must NOT expose sensitive fields
    forbidden = {"groq_key", "elevenlabs_key", "env_file", "warnings", "groq_model", "elevenlabs_model", "elevenlabs_voice_id"}
    assert forbidden.isdisjoint(set(body.keys()))


def test_auth_signup_signin_me_signout_flow():
    email = f"testuser-{uuid.uuid4().hex[:8]}@example.com"
    password = "StrongPass123!"
    name = "Test User"

    # signup
    r = client.post("/api/auth/signup", json={"name": name, "email": email, "password": password})
    assert r.status_code == 200
    data = r.json()
    assert data["ok"] is True
    assert data["user"]["email"] == email
    assert data["user"]["name"] == name
    token = data["token"]

    # me
    r = client.get("/api/auth/me", headers={"Authorization": f"Bearer {token}"})
    assert r.status_code == 200
    assert r.json()["user"]["email"] == email

    # signout
    r = client.post("/api/auth/signout")
    assert r.status_code == 200
    assert r.json()["ok"] is True

    # signin
    r = client.post("/api/auth/signin", json={"email": email, "password": password})
    assert r.status_code == 200
    token2 = r.json()["token"]

    # me with new token
    r = client.get("/api/auth/me", headers={"Authorization": f"Bearer {token2}"})
    assert r.status_code == 200
    assert r.json()["user"]["name"] == name


def test_signin_rejects_bad_password():
    email = f"badpass-{uuid.uuid4().hex[:8]}@example.com"
    password = "StrongPass123!"
    r = client.post("/api/auth/signup", json={"name": "Bad Pass", "email": email, "password": password})
    assert r.status_code == 200

    r = client.post("/api/auth/signin", json={"email": email, "password": "wrong-password"})
    assert r.status_code == 401
