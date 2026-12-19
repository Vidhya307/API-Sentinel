
import requests

BASE_URL = "http://127.0.0.1:8000"


def test_get_all_users():
    response = requests.get(f"{BASE_URL}/users")

    assert response.status_code == 200

    data = response.json()

    assert isinstance(data, list)
    assert len(data) > 0



def test_get_existing_user(request):
    response = requests.get(f"{BASE_URL}/users/1")

    expected_status = 200

    # Attach API details to this test for the bug reporter
    request.node.user_properties.extend([
        ("endpoint", "/users/1"),
        ("expected_status", expected_status),
        ("actual_status", response.status_code)
    ])

    assert response.status_code == expected_status

    data = response.json()
    assert data["name"] == "Arun"
    assert data["id"] == 1



def test_get_invalid_user():
    response = requests.get(f"{BASE_URL}/users/999")

    assert response.status_code == 404

    data = response.json()

    assert data["detail"] == "User not found"


def test_create_user():
    user = {
        "name": "Kavin",
        "email": "kavin@gmail.com"
    }

    response = requests.post(
        f"{BASE_URL}/users",
        json=user
    )

    assert response.status_code == 201

    data = response.json()

    assert data["name"] == "Kavin"
    assert data["email"] == "kavin@gmail.com"
