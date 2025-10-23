import pytest
from app import app  # your Flask app


@pytest.fixture
def client():
    with app.test_client() as client:
        app.database = {}
        yield client
