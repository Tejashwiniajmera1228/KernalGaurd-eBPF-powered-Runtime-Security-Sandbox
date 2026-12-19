
import pytest

from fastapi.testclient import TestClient
from app.main import app
from app import database
from app.crud import get_all_process_events


client = TestClient(app)


@pytest.fixture
def setup_test_database(tmp_path, monkeypatch):
    test_db_path = tmp_path / "test_kernelguard.db"

    monkeypatch.setattr(database, "DATABASE_PATH", test_db_path)

    database.initialize_database()

    yield


def test_root_endpoint():
    response = client.get("/")

    assert response.status_code == 200

    data = response.json()

    assert data["project"] == "KernelGuard"
    assert data["status"] == "online"


def test_health_endpoint():
    response = client.get("/health")

    assert response.status_code == 200

    data = response.json()

    assert data["status"] == "healthy"
    assert data["project"] == "KernelGuard"
    assert "timestamp" in data


def test_create_process_event(setup_test_database):
    event = {
        "pid": 1234,
        "ppid": 100,
        "process_name": "python",
        "executable_path": "/usr/bin/python",
        "event_type": "process_start",
        "risk_score": 30
    }

    response = client.post("/events", json=event)

    assert response.status_code == 201

    data = response.json()

    assert data["message"] == "Process event created successfully"
    assert data["process_name"] == "python"
    assert data["event_id"] > 0

    stored_events = get_all_process_events()

    assert len(stored_events) == 1
    assert stored_events[0]["pid"] == 1234


def test_create_invalid_process_event(setup_test_database):
    event = {
        "pid": -1,
        "ppid": 100,
        "process_name": "python",
        "executable_path": "/usr/bin/python",
        "event_type": "process_start",
        "risk_score": 30
    }

    response = client.post("/events", json=event)

    assert response.status_code == 422
