def test_root(client):
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {"message": "Service is running"}


def test_health(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_admin_health(client):
    response = client.get("/internal/admin/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_docs(client):
    response = client.get("/docs")

    assert response.status_code == 200
