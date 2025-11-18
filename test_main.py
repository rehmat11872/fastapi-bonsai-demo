import pytest
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_add_user():
    # Test adding a new user
    user_data = {"name": "Charlie"}
    response = client.post("/add_user", json=user_data)
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "Charlie"
    assert data["id"] == 3  # Should be next ID after existing users

def test_get_user_existing():
    # Test getting an existing user
    response = client.get("/users/1")
    assert response.status_code == 200
    data = response.json()
    assert data == {"id": 1, "name": "Alice"}

def test_get_user_nonexistent():
    # Test getting a non-existent user
    response = client.get("/users/999")
    assert response.status_code == 404
    data = response.json()
    assert data["detail"] == "User not found"

def test_add_multiple_users():
    # Test adding multiple users
    user1 = {"name": "David"}
    user2 = {"name": "Eve"}

    response1 = client.post("/add_user", json=user1)
    assert response1.status_code == 200
    assert response1.json()["id"] == 3

    response2 = client.post("/add_user", json=user2)
    assert response2.status_code == 200
    assert response2.json()["id"] == 4