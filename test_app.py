from app import app


def test_home_page():

    response = app.test_client().get("/")

    assert response.status_code == 200


def test_api_status():

    response = app.test_client().get("/api/status")

    assert response.status_code == 200


def test_health():

    response = app.test_client().get("/health")

    assert response.status_code == 200