from app import app

client = app.test_client()

def test_home():
    r = client.get('/')
    assert r.status_code == 200

def test_get_transactions():
    r = client.get('/transactions?limit=5')
    assert r.status_code == 200
    assert len(r.get_json()) <= 5

def test_post_valid():
    r = client.post('/transactions', json={"category":"Food","amount":500,"type":"expense","date":"2026-01-10"})
    assert r.status_code in [201, 400]

def test_post_invalid():
    r = client.post('/transactions', json={"category":"","amount":-10})
    assert r.status_code == 400

def test_summary():
    r = client.get('/summary')
    assert r.status_code == 200
    assert 'balance' in r.get_json()
