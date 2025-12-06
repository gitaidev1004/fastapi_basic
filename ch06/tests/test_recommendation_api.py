from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_content_recommend():
    response = client.get("/recommend/content?user_id=1")
    assert response.status_code == 200
    data = response.json()
    assert "recommendations" in data

def test_hybrid_recommend():
    response = client.get("/recommend/hybrid?user_id=1")
    assert response.status_code == 200
