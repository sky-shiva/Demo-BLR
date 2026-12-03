import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import pytest
from fastapi.testclient import TestClient
from src.main import app
from src.routes import tasks as task_module

client = TestClient(app)


@pytest.fixture(autouse=True)
def reset_tasks():
    task_module.tasks.clear()
    task_module.task_id_counter = 1
    yield


def test_health():
    response = client.get("/health")
    assert response.status_code == 200


def test_home():
    response = client.get("/")
    assert response.status_code == 200


def test_create_task():
    response = client.post(
        "/tasks",
        json={"title": "Learn Docker", "description": "Practice containers"}
    )

    assert response.status_code == 200
    assert response.json()["title"] == "Learn Docker"


def test_get_tasks():
    client.post("/tasks", json={"title": "Task 1"})
    response = client.get("/tasks")

    assert response.status_code == 200
    assert len(response.json()) == 1


def test_get_task_by_id():
    client.post("/tasks", json={"title": "Task 1"})

    response = client.get("/tasks/1")

    assert response.status_code == 200
    assert response.json()["id"] == 1


def test_update_task():
    client.post("/tasks", json={"title": "Task 1"})

    response = client.put(
        "/tasks/1",
        json={
            "title": "Updated task",
            "description": "Updated",
            "completed": True
        }
    )

    assert response.status_code == 200
    assert response.json()["completed"] is True


def test_delete_task():
    client.post("/tasks", json={"title": "Task 1"})

    response = client.delete("/tasks/1")

    assert response.status_code == 200
    assert client.get("/tasks").json() == []


def test_task_not_found():
    response = client.get("/tasks/999")
    assert response.status_code == 404