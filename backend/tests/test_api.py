from fastapi.testclient import TestClient
from uuid import uuid4
from app.main import app
client=TestClient(app)
def test_health(): assert client.get('/api/health').json() == {'status':'ok'}
def test_create_and_list_project():
    name=f'test-api-project-{uuid4()}'
    assert client.post('/api/projects',json={'name':name,'description':'test'}).status_code == 201
    assert any(p['name']==name for p in client.get('/api/projects').json())
