from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_register_login_and_crud_job():
    register = client.post('/auth/register', json={'email': 'demo@example.com', 'password': 'secret123'})
    assert register.status_code == 201
    token = register.json()['access_token']
    headers = {'Authorization': f'Bearer {token}'}

    created = client.post('/jobs', json={'company': 'Acme', 'position': 'Python Developer', 'status': 'applied'}, headers=headers)
    assert created.status_code == 201
    job_id = created.json()['id']

    jobs = client.get('/jobs', headers=headers)
    assert jobs.status_code == 200
    assert len(jobs.json()) >= 1

    stats = client.get('/jobs/stats', headers=headers)
    assert stats.status_code == 200
    assert stats.json()['total'] >= 1

    updated = client.patch(f'/jobs/{job_id}', json={'status': 'interview'}, headers=headers)
    assert updated.status_code == 200
    assert updated.json()['status'] == 'interview'
