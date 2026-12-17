import pytest
fastapi = pytest.importorskip("fastapi")
pytest.importorskip("httpx")
from fastapi.testclient import TestClient
from api.main import app
c = TestClient(app)

def test_health():
    assert c.get("/health").json()["status"] == "ok"
def test_ask_and_acl():
    r = c.post("/ask", json={"question": "How many days of annual leave do employees get?", "architecture": "vector"}, headers={"x-role": "public"})
    assert r.status_code == 200 and "24 days" not in r.json()["answer"]
    r = c.post("/ask", json={"question": "How many days of annual leave do employees get?", "architecture": "vector"}, headers={"x-role": "hr"})
    assert "24" in r.json()["answer"]
def test_validation_and_errors():
    assert c.post("/ask", json={"question": "  "}).status_code == 422
    assert c.post("/ask", json={"question": "hi", "architecture": "nope"}).status_code == 404
    assert c.post("/ask", json={"question": "hi"}, headers={"x-role": "root"}).status_code == 403
