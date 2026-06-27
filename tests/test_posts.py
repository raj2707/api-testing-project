import pytest

def test_get_all_posts(api_client, base_url):
    response = api_client.get(f"{base_url}/posts")
    assert response.status_code == 200
    assert len(response.json()) == 100

def test_get_single_post(api_client, base_url):
    response = api_client.get(f"{base_url}/posts/1")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == 1
    assert data["userId"] == 1
    assert "title" in data
    assert "body" in data

def test_create_post(api_client, base_url):
    payload = {
        "title": "Test post",
        "body": "Acesta e un test",
        "userId": 1
    }
    response = api_client.post(f"{base_url}/posts", json=payload)
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == "Test post"
    assert data["userId"] == 1
    assert "id" in data

def test_update_post(api_client, base_url):
    payload = {
        "id": 1,
        "title": "Titlu actualizat",
        "body": "Body actualizat",
        "userId": 1
    }
    response = api_client.put(f"{base_url}/posts/1", json=payload)
    assert response.status_code == 200
    assert response.json()["title"] == "Titlu actualizat"

def test_delete_post(api_client, base_url):
    response = api_client.delete(f"{base_url}/posts/1")
    assert response.status_code == 200

@pytest.mark.parametrize("user_id,expected_count", [
    (1, 10),
    (2, 10),
    (3, 10),
])
def test_posts_per_user(api_client, base_url, user_id, expected_count):
    response = api_client.get(f"{base_url}/posts", params={"userId": user_id})
    assert response.status_code == 200
    data = response.json()
    assert len(data) == expected_count