
import pytest
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"

def test_get_all_users(api_client, base_url):
    response = api_client.get(f"{base_url}/users")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 10
    assert "name" in data[0]
    assert "email" in data[0]

def test_get_single_user(api_client, base_url):
    response = api_client.get(f"{base_url}/users/1")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == 1
    assert data["name"] == "Leanne Graham"
    assert data["email"] == "Sincere@april.biz"

def test_get_user_not_found(api_client, base_url):
    response = api_client.get(f"{base_url}/users/999")
    assert response.status_code == 404

def test_user_has_required_fields(api_client, base_url):
    response = api_client.get(f"{base_url}/users/1")
    data = response.json()
    required_fields = ["id", "name", "username", "email", "phone", "website"]
    for field in required_fields:
        assert field in data, f"Lipsește câmpul: {field}"

@pytest.mark.parametrize("user_id", [1, 2, 3, 4, 5])

def test_get_multiple_users(api_client, base_url, user_id):
    response = api_client.get(f"{base_url}/users/{user_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == user_id
    assert "name" in data
    assert "email" in data