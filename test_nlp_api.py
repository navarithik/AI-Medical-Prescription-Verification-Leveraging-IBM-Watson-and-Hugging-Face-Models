from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_nlp_extract_missing_text():
    resp = client.post("/api/nlp/extract", json={"text": ""})
    assert resp.status_code in (400, 422)

def test_nlp_extract_basic():
    sample = "Prescribe Ibuprofen 400mg every 6 hours for pain."
    resp = client.post("/api/nlp/extract", json={"text": sample})
    assert resp.status_code == 200
    data = resp.json()
    assert "drugs" in data
    assert isinstance(data["drugs"], list)
    # Either mock or real extraction should produce a list (may be empty depending on model), but mock produces one entry
    if data["drugs"]:
        entry = data["drugs"][0]
        assert "name" in entry
