from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_root():
    assert client.get("/").json() == {"service": "claims-status"}


def test_get_claim():
    assert client.get("/claims/CLM-1042").json()["status"] == "approved"
    assert client.get("/claims/nope").status_code == 404


def test_stats():
    assert client.get("/stats?status=rejected").json()["count"] == 1


def test_search():
    assert "CLM-1042" in client.get("/search?q=water").text
