import pytest

@pytest.fixture
def base_url():
    return "https://jsonplaceholder.typicode.com"

@pytest.fixture
def post_payload():
    return {
        "title": "QA test title",
        "body": "QA test body",
        "userId": 1
    }

@pytest.fixture
def todo_payload():
    return {
        "title": "QA todo title",
        "completed": False,
        "userId": 1
    }