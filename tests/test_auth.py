
import requests

BASE_URL = "http://127.0.0.1:8000"


def test_valid_login():
    credentials = {
        "username": "admin",
        "password": "admin123"
    }

    response = requests.post(
        f"{BASE_URL}/login",
        json=credentials
    )

    assert response.status_code == 200

    data = response.json()

    assert data["message"] == "Login successful"
    assert data["token"] == "demo-token"


def test_invalid_login():
    credentials = {
        "username": "vidhya",
        "password": "admin123"
    }

    response = requests.post(
        f"{BASE_URL}/login",
        json=credentials
    )

    assert response.status_code == 401
