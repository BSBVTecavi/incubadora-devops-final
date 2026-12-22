from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_healthcheck():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["estado"] == "ok"


def test_version_is_available():
    response = client.get("/version")
    assert response.status_code == 200
    assert "version" in response.json()


def test_create_and_list_incubadora():
    payload = {"nombre": "Incubadora Lima", "temperatura": 37.5, "alerta": False}
    created = client.post("/incubadoras", json=payload)
    assert created.status_code == 201
    assert created.json()["nombre"] == payload["nombre"]

    listed = client.get("/incubadoras")
    assert listed.status_code == 200
    assert any(row["nombre"] == payload["nombre"] for row in listed.json())


def test_missing_incubadora_returns_404():
    response = client.get("/incubadoras/999999")
    assert response.status_code == 404
