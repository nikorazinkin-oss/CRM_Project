import pytest
from app import db
from app.models.user import User
from app.models.project import Project
from app.models.task import Task
from flask_jwt_extended import create_access_token

def create_worker():
    user = User(
        username="testworker",
        email="test@example.com",
        role="worker"
    )
    user.set_password("Password123!")
    db.session.add(user)
    db.session.commit()
    return user


def test_home_page(client):
    response = client.get("/")
    assert response.status_code == 200


def test_health_endpoint(client):
    response = client.get("/health")
    assert response.status_code == 200


def test_register(client):
    response = client.post(
        "/api/auth/register",
        json={
            "username": "newuser",
            "email": "new@example.com",
            "password": "Password123!"
        }
    )
    assert response.status_code == 201


def test_login(client):
    with client.application.app_context():
        user = create_worker()

    response = client.post(
        "/api/auth/login",
        json={
            "email": "test@example.com",
            "password": "Password123!"
        }
    )
    assert response.status_code == 200
    assert "access_token" in response.json


def test_login_without_password(client):
    response = client.post(
        "/api/auth/login",
        json={"email": "test@example.com"}
    )
    assert response.status_code == 400


def test_tasks_without_token(client):
    response = client.get("/api/tasks")
    assert response.status_code == 401