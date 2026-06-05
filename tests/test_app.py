import pytest
from app import app

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_health_endpoint(client):
    response = client.get('/health')
    assert response.status_code == 200
    assert response.get_json() == {'status': 'ok'}

def test_hello_endpoint(client):
    response = client.get('/')
    assert response.status_code == 200
    assert response.data.decode() == 'Hello World'

def test_health_invalid_method(client):
    response = client.post('/health')
    assert response.status_code == 405

def test_not_found(client):
    response = client.get('/nonexistent')
    assert response.status_code == 404