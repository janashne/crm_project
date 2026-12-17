import pytest
from unittest.mock import patch
from main import create_app

@pytest.fixture
def client():
    app = create_app()
    app.config.update(TESTING=True, SQLALCHEMY_DATABASE_URI='sqlite:///:memory:')
    with app.test_client() as c:
        yield c

def test_register_and_login(client):
    r = client.post('/api/auth/register', json={'email': 'a@b.c', 'password': '123'})
    assert r.status_code == 201
    r = client.post('/api/auth/login', json={'email': 'a@b.c', 'password': '123'})
    assert r.status_code == 200
    assert 'access_token' in r.get_json()

def test_login_wrong_password(client):
    client.post('/api/auth/register', json={'email': 'x@y.z', 'password': '123'})
    r = client.post('/api/auth/login', json={'email': 'x@y.z', 'password': 'bad'})
    assert r.status_code == 401

def test_tasks_require_token(client):
    r = client.get('/api/tasks')
    assert r.status_code == 401

def test_create_task_with_token(client):
    client.post('/api/auth/register', json={'email': 'c@d.e', 'password': '123'})
    token = client.post('/api/auth/login', json={'email': 'c@d.e', 'password': '123'}).get_json()['access_token']
    with patch('app.repositories.task_repo.TaskRepository.create') as mock_create:
        mock_create.return_value = type('T', (), {'id': 1, 'title': 'Mock', 'status': 'todo'})()
        r = client.post('/api/tasks', json={'title': 'Mock', 'project_id': 1},
                        headers={'Authorization': f'Bearer {token}'})
        assert r.status_code == 201

def test_update_status_not_found(client):
    client.post('/api/auth/register', json={'email': 'e@f.g', 'password': '123'})
    token = client.post('/api/auth/login', json={'email': 'e@f.g', 'password': '123'}).get_json()['access_token']
    with patch('app.repositories.task_repo.TaskRepository.update_status', return_value=None):
        r = client.put('/api/tasks/999/status', json={'status': 'done'},
                       headers={'Authorization': f'Bearer {token}'})
        assert r.status_code == 404