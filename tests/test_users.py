import pytest
import requests


def assert_user_structure(data):
    assert "id" in data
    assert "name" in data
    assert "username" in data
    assert "email" in data
    assert "address" in data
    assert "phone" in data
    assert "website" in data
    assert "company" in data


def assert_user_types(data):
    assert isinstance(data["id"], int)
    assert isinstance(data["name"], str)
    assert isinstance(data["username"], str)
    assert isinstance(data["email"], str)
    assert isinstance(data["address"], dict)
    assert isinstance(data["phone"], str)
    assert isinstance(data["website"], str)
    assert isinstance(data["company"], dict)


@pytest.mark.parametrize("user_id", [1, 2, 3])
def test_get_existing_users(base_url, user_id):
    response = requests.get(f"{base_url}/users/{user_id}")

    assert response.status_code == 200

    data = response.json()

    assert_user_structure(data)
    assert_user_types(data)
    assert data["id"] == user_id


@pytest.mark.parametrize("user_id", [9999, 10000, 123456])
def test_get_not_existing_users(base_url, user_id):
    response = requests.get(f"{base_url}/users/{user_id}")

    assert response.status_code == 404


def test_get_users_list(base_url):
    response = requests.get(f"{base_url}/users")

    assert response.status_code == 200

    data = response.json()

    assert isinstance(data, list)
    assert len(data) > 0

    first_user = data[0]

    for user in data:
        assert_user_structure(user)
        assert_user_types(user)