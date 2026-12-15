import pytest
from app import app as flask_app

@pytest.fixture
def client():
    flask_app.config['TESTING'] = True

    with flask_app.test_client() as client:
        yield client

@pytest.mark.parametrize("url", [
    "/",
    "/experiences",
    "/formations",
    "/projects",
    "/competences",
    "/contact",
])
def test_pages(client, url):
    response = client.get(url)

    assert response.status_code == 200