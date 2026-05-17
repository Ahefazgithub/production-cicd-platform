import pytest
from app import create_app, db as _db

@pytest.fixture
def app():
    app = create_app("dev")
    app.config["TESTING"] = True
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///:memory:"
    return app

@pytest.fixture
def client(app):
    with app.app_context():
        _db.create_all()
        yield app.test_client()
        _db.drop_all()

def test_health_check(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json["status"] == "healthy"

def test_get_tasks_empty(client):
    response = client.get("/tasks")
    assert response.status_code == 200
    assert response.json["tasks"] == []

def test_create_task(client):
    response = client.post("/tasks", json={
        "title": "Test task",
        "description": "Test description"
    })
    assert response.status_code == 201
    assert response.json["title"] == "Test task"

def test_create_task_no_title(client):
    response = client.post("/tasks", json={})
    assert response.status_code == 400

def test_get_task(client):
    client.post("/tasks", json={"title": "Task 1"})
    response = client.get("/tasks/1")
    assert response.status_code == 200
    assert response.json["title"] == "Task 1"

def test_update_task(client):
    client.post("/tasks", json={"title": "Old title"})
    response = client.put("/tasks/1", json={"title": "New title", "done": True})
    assert response.status_code == 200
    assert response.json["title"] == "New title"
    assert response.json["done"] == True

def test_delete_task(client):
    client.post("/tasks", json={"title": "To delete"})
    response = client.delete("/tasks/1")
    assert response.status_code == 200
    assert response.json["message"] == "task deleted"
