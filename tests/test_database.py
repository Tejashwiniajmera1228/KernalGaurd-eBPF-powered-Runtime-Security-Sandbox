
import pytest

from app.database import get_connection, initialize_database
from app.crud import create_process_event, get_all_process_events
from app.schemas import ProcessEvent


@pytest.fixture
def setup_database():
    initialize_database()

    with get_connection() as connection:
        connection.execute("DELETE FROM process_events")
        connection.commit()

    yield


def test_insert_process_event(setup_database):
    event = ProcessEvent(
        pid=1234,
        ppid=100,
        process_name="python",
        executable_path="/usr/bin/python",
        event_type="process_start",
        risk_score=30,
    )

    event_id = create_process_event(event)

    assert event_id is not None
    assert event_id > 0


def test_retrieve_process_event(setup_database):
    event = ProcessEvent(
        pid=5678,
        ppid=200,
        process_name="bash",
        executable_path="/usr/bin/bash",
        event_type="process_start",
        risk_score=20,
    )

    create_process_event(event)

    events = get_all_process_events()

    assert len(events) == 1
    assert events[0]["pid"] == 5678
    assert events[0]["process_name"] == "bash"


def test_empty_database(setup_database):
    events = get_all_process_events()

    assert events == []
