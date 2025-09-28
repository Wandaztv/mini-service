from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_index_get():
    r = client.get('/')
    assert r.status_code == 200

def test_submit_and_list():
    r = client.post('/submit', data={'text': 'hello from test'})
    assert r.status_code in (200, 303)
    r = client.get('/')
    assert r.status_code == 200
    assert 'hello from test' in r.text
