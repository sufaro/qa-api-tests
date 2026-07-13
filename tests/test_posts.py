import pytest
import requests


def assert_post_structure(data):
    assert "id" in data
    assert "title" in data
    assert "body" in data
    assert "userId" in data


def assert_post_types(data):
    assert isinstance(data["id"], int)
    assert isinstance(data["title"], str)
    assert isinstance(data["body"], str)
    assert isinstance(data["userId"], int)


@pytest.mark.parametrize("post_id", [1, 2, 3])
def test_get_existing_posts(base_url, post_id):
    response = requests.get(f"{base_url}/posts/{post_id}")

    assert response.status_code == 200

    data = response.json()

    assert_post_structure(data)
    assert_post_types(data)
    assert data["id"] == post_id


@pytest.mark.parametrize("post_id", [9999, 10000, 123456])
def test_get_not_existing_posts(base_url, post_id):
    response = requests.get(f"{base_url}/posts/{post_id}")

    assert response.status_code == 404


def test_create_post(base_url, post_payload):
    response = requests.post(f"{base_url}/posts", json=post_payload)

    assert response.status_code == 201

    data = response.json()

    assert_post_structure(data)
    assert_post_types(data)

    assert data["title"] == post_payload["title"]
    assert data["body"] == post_payload["body"]
    assert data["userId"] == post_payload["userId"]


def test_update_post_put(base_url, post_payload):
    response = requests.put(f"{base_url}/posts/2", json=post_payload)

    assert response.status_code == 200

    data = response.json()

    assert_post_structure(data)
    assert_post_types(data)

    assert data["id"] == 2
    assert data["title"] == post_payload["title"]
    assert data["body"] == post_payload["body"]
    assert data["userId"] == post_payload["userId"]


def test_update_post_patch(base_url):
    payload = {
        "body": "Updated body via PATCH"
    }

    response = requests.patch(f"{base_url}/posts/2", json=payload)

    assert response.status_code == 200

    data = response.json()

    assert_post_structure(data)
    assert_post_types(data)

    assert data["id"] == 2
    assert data["body"] == payload["body"]


def test_delete_post(base_url):
    response = requests.delete(f"{base_url}/posts/2")

    assert response.status_code == 200
    assert response.json() == {}