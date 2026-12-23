from app.process_monitor import get_running_processes
import pytest

from fastapi.testclient import TestClient
from app.main import app
from app import database
from app.crud import get_all_process_events
from app.schemas import ProcessEvent
from app.crud import create_process_event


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

def test_get_events_empty(setup_test_database):
    response = client.get("/events")

    assert response.status_code == 200

    data = response.json()

    assert data["total_events"] == 0
    assert data["events"] == []


def test_get_events_with_data(setup_test_database):
    event = {
        "pid": 1234,
        "ppid": 100,
        "process_name": "python",
        "executable_path": "/usr/bin/python",
        "event_type": "process_start",
        "risk_score": 30
    }

    create_response = client.post("/events", json=event)

    assert create_response.status_code == 201

    response = client.get("/events")

    assert response.status_code == 200

    data = response.json()

    assert data["total_events"] == 1
    assert data["events"][0]["pid"] == 1234
    assert data["events"][0]["process_name"] == "python"
def test_get_processes_endpoint():
    response = client.get("/processes")

    assert response.status_code == 200

    data = response.json()

    assert "total_processes" in data
    assert "processes" in data
    assert data["total_processes"] == len(data["processes"])


def test_get_processes_contains_required_fields():
    response = client.get("/processes")

    assert response.status_code == 200

    data = response.json()

    if data["processes"]:
        process = data["processes"][0]

        required_fields = [
            "pid",
            "ppid",
            "process_name",
            "executable_path",
            "username",
            "status"
        ]

        for field in required_fields:
            assert field in process
def test_scan_and_store_processes():
    response = client.post("/processes/scan")

    assert response.status_code == 200

    data = response.json()

    assert data["message"] == "Processes scanned and stored successfully"
    assert data["total_processes_detected"] >= 0
    assert data["total_events_saved"] == data["total_processes_detected"]
    assert isinstance(data["event_ids"], list)


def test_scanned_processes_are_stored(setup_test_database):
    response = client.post("/processes/scan")

    assert response.status_code == 200

    events_response = client.get("/events")

    assert events_response.status_code == 200

    events_data = events_response.json()

    assert events_data["total_events"] == response.json()["total_events_saved"]

    if events_data["events"]:
        assert events_data["events"][0]["event_type"] == "process_detected"
def test_scan_calculates_and_stores_risk_scores(
    setup_test_database, monkeypatch
):
    mock_processes = [
        {
            "pid": 1001,
            "ppid": 100,
            "process_name": "python",
            "executable_path": "/usr/bin/python",
            "username": "teju_ajmera",
            "status": "running"
        },
        {
            "pid": 1002,
            "ppid": 100,
            "process_name": "nc",
            "executable_path": "/tmp/nc",
            "username": "teju_ajmera",
            "status": "running"
        }
    ]

    monkeypatch.setattr(
        "app.main.get_running_processes",
        lambda: mock_processes
    )

    response = client.post("/processes/scan")

    assert response.status_code == 200
    assert response.json()["total_events_saved"] == 2

    events_response = client.get("/events")

    assert events_response.status_code == 200

    events = events_response.json()["events"]

    scores = {
        event["process_name"]: event["risk_score"]
        for event in events
    }

    assert scores["python"] == 0
    assert scores["nc"] == 70
def test_get_events_includes_risk_level(setup_test_database):
    event = ProcessEvent(
        pid=1003,
        ppid=100,
        process_name="nc",
        executable_path="/tmp/nc",
        event_type="process_detected",
        risk_score=70
    )

    create_process_event(event)

    response = client.get("/events")

    assert response.status_code == 200

    data = response.json()

    assert data["total_events"] == 1

    saved_event = data["events"][0]

    assert saved_event["risk_score"] == 70
    assert saved_event["risk_level"] == "High"