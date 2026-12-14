
from app import app


def test_home():
    response = app.test_client().get("/")
    assert response.status_code == 200


def test_health():
    response = app.test_client().get("/health")
    assert response.status_code == 200


def test_add_numbers():
    response = app.test_client().get("/add/10/20")

    data = response.get_json()

    assert response.status_code == 200
    assert data["result"] == 30
