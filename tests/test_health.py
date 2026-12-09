import pytest
from app import app

@pytest.fixture
def client():
    with app.test_client() as client:
        yield client

@pytest.mark.parametrize("endpoint, expected_status", [("/health", 200),])
def test_health_check(client, endpoint, expected_status):
    response = client.get(endpoint)
    assert response.status_code == expected_status
    
def test_health_check_response(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json == {'service': 'warehouse-status', 'status': 'ok'}    
