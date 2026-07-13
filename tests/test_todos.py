import pytest
import requests


def assert_todo_structure(data):
    assert "id" in data
    assert "title" in data
    assert "completed" in data
    assert "userId" in data


def assert_todo_types(data):
    assert isinstance(data["id"], int)
    assert isinstance(data["title"], str)
    assert isinstance(data["completed"], bool)
    assert isinstance(data["userId"], int)


@pytest.mark.parametrize("todo_id", [1, 2, 3])
def test_get_existing_todos(base_url, todo_id):
    response = requests.get(f"{base_url}/todos/{todo_id}")

    assert response.status_code == 200

    data = response.json()

    assert_todo_structure(data)
    assert_todo_types(data)
    assert data["id"] == todo_id


@pytest.mark.parametrize("todo_id", [9999, 10000, 123456])
def test_get_not_existing_todos(base_url, todo_id):
    response = requests.get(f"{base_url}/todos/{todo_id}")

    assert response.status_code == 404


def test_create_todo(base_url, todo_payload):
    response = requests.post(f"{base_url}/todos", json=todo_payload)

    assert response.status_code == 201

    data = response.json()

    assert_todo_structure(data)
    assert_todo_types(data)

    assert data["title"] == todo_payload["title"]
    assert data["completed"] == todo_payload["completed"]
    assert data["userId"] == todo_payload["userId"]


def test_update_todo_patch(base_url):
    payload = {
        "completed": True
    }

    response = requests.patch(f"{base_url}/todos/2", json=payload)

    assert response.status_code == 200

    data = response.json()

    assert_todo_structure(data)
    assert_todo_types(data)

    assert data["id"] == 2
    assert data["completed"] == payload["completed"]