from fastapi.testclient import TestClient
from app import app

client = TestClient(app)

def test_devops():
    response = client.get("/devops")
    assert response.status_code == 200
    assert response.json() == {"message": "Hello DevOps! Version 2"}

def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}

def test_ready():
    response = client.get("/ready")
    assert response.status_code == 200
    assert response.json() == {"status": "ready"}

def test_version():
    response = client.get("/version")
    assert response.status_code == 200
    assert response.json() == {"version": "2.0.0"}

def test_nonexistent():
    response = client.get("/nonexistent")
    assert response.status_code == 404
    assert response.json() == {"detail": "Not Found"}

