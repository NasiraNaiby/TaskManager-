import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine, event
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.main import app
from app.database import Base, get_db


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_tasks_without_token():
    response = client.get("/tasks/")
    assert response.status_code == 401


def test_invalid_email():
    response = client.post(
        "/auth/register",
        json={
            "username": "testuser",
            "email": "invalidemail",
            "password": "Test123456!"
        }
    )
    assert response.status_code == 422



@pytest.fixture(autouse=True)
def test_database():
    engine = create_engine(
        "sqlite:///:memory:",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool
    )

    @event.listens_for(engine, "connect")
    def enable_foreign_keys(connection, record):
        connection.execute("PRAGMA foreign_keys=ON")

    TestingSession = sessionmaker(bind=engine)
    Base.metadata.create_all(bind=engine)

    def override_get_db():
        db = TestingSession()
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = override_get_db

    try:
        yield
    finally:
        app.dependency_overrides.clear()
        engine.dispose()


client = TestClient(app)


def test_register():
    response = client.post(
        "/auth/register",
        json={
            "username": "testuser",
            "email": "test@example.com",
            "password": "Test123456!"
        }
    )

    assert response.status_code == 201
    assert response.json()["email"] == "test@example.com"
    assert "password_hash" not in response.json()
    assert "password" not in response.json()


def test_login():
    client.post(
        "/auth/register",
        json={
            "username": "testuser",
            "email": "test@example.com",
            "password": "Test123456!"
        }
    )

    response = client.post(
        "/auth/login",
        data={
            "username": "test@example.com",
            "password": "Test123456!"
        }
    )

    assert response.status_code == 200
    assert "access_token" in response.json()
    assert response.json()["token_type"] == "bearer"


def test_invalid_login():
    response = client.post(
        "/auth/login",
        data={
            "username": "unknown@example.com",
            "password": "WrongPassword"
        }
    )

    assert response.status_code == 401


def get_auth_headers(email="test@example.com"):
    response = client.post(
        "/auth/register",
        json={
            "username": "testuser",
            "email": email,
            "password": "Test123456!"
        }
    )
    assert response.status_code == 201

    response = client.post(
        "/auth/login",
        data={
            "username": email,
            "password": "Test123456!"
        }
    )
    assert response.status_code == 200

    token = response.json()["access_token"]

    return {"Authorization": f"Bearer {token}"}


def test_task_crud():
    headers = get_auth_headers()

    # CREATE
    response = client.post(
        "/tasks/",
        json={"title": "Apprendre FastAPI"},
        headers=headers
    )
    assert response.status_code == 201
    task_id = response.json()["task_id"]

    # READ
    response = client.get(
        f"/tasks/{task_id}",
        headers=headers
    )
    assert response.status_code == 200
    assert response.json()["title"] == "Apprendre FastAPI"

    # LIST
    response = client.get("/tasks/", headers=headers)
    assert response.status_code == 200
    assert len(response.json()) == 1

    # UPDATE
    response = client.patch(
        f"/tasks/{task_id}",
        json={"status": "completed"},
        headers=headers
    )
    assert response.status_code == 200
    assert response.json()["status"] == "completed"

    # DELETE
    response = client.delete(
        f"/tasks/{task_id}",
        headers=headers
    )
    assert response.status_code == 204

    # Vérification de la suppression
    response = client.get(
        f"/tasks/{task_id}",
        headers=headers
    )
    assert response.status_code == 404


# test user isolaiton


def test_user_isolation():
    headers_a = get_auth_headers("usera@example.com")
    headers_b = get_auth_headers("userb@example.com")

    # Création d'une tâche par utilisateur A
    response = client.post(
        "/tasks/",
        json={"title": "Tâche privée"},
        headers=headers_a
    )
    assert response.status_code == 201
    task_id = response.json()["task_id"]

    # Utilisateur B : liste vide
    response = client.get("/tasks/", headers=headers_b)
    assert response.status_code == 200
    assert response.json() == []

    # Accès interdit
    response = client.get(
        f"/tasks/{task_id}",
        headers=headers_b
    )
    assert response.status_code == 404

    # Modification interdite
    response = client.patch(
        f"/tasks/{task_id}",
        json={"title": "Modification interdite"},
        headers=headers_b
    )
    assert response.status_code == 404

    # Suppression interdite
    response = client.delete(
        f"/tasks/{task_id}",
        headers=headers_b
    )
    assert response.status_code == 404

    # Vérification de la tâche originale
    response = client.get(
        f"/tasks/{task_id}",
        headers=headers_a
    )
    assert response.status_code == 200
    assert response.json()["title"] == "Tâche privée"

def test_filter_tasks():
    headers = get_auth_headers()

    response = client.post(
        "/tasks/",
        json={"title": "Tâche en attente"},
        headers=headers
    )
    assert response.status_code == 201

    response = client.get(
        "/tasks/?status=pending",
        headers=headers
    )
    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["status"] == "pending"

    response = client.get(
        "/tasks/?status=completed",
        headers=headers
    )
    assert response.status_code == 200
    assert response.json() == []