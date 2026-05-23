import requests
import pytest

@pytest.fixture
def base_url():
    return "https://jsonplaceholder.typicode.com"

def test_get_user(base_url):
    res = requests.get(f"{base_url}/users/1")
    assert res.status_code == 200
    data = res.json()
    assert data["id"] == 1
    assert "name" in data



