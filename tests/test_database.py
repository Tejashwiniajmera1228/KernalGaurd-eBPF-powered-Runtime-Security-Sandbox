
import pytest

from app.database import initialize_database
from app.crud import create_process_event, get_all_process_events
from app.schemas import ProcessEvent


@pytest.fixture
def setup_database(tmp_path):
    db_path = tmp_path / "test_kernelguard.db"
    initialize_database(db_path)
    return db_path


def test_insert_process_event(setup_database):
    event = ProcessEvent(
        pid=1234,
        ppid=100,
        process_name="python",
        executable_path="/usr/bin/python",
        event_type="process_start",
        risk_score=30,
    )

    event_id = create_process_event(event, setup_database)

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

    create_process_event(event, setup_database)

    events = get_all_process_events(setup_database)

    assert len(events) == 1
    assert events[0]["pid"] == 5678
    assert events[0]["process_name"] == "bash"


def test_empty_database(setup_database):
    events = get_all_process_events(setup_database)
    assert events == []


def test_multiple_process_events(setup_database):
    event1 = ProcessEvent(
        pid=111,
        ppid=1,
        process_name="python",
        executable_path="/usr/bin/python",
        event_type="process_start",
        risk_score=10,
    )

    event2 = ProcessEvent(
        pid=222,
        ppid=1,
        process_name="bash",
        executable_path="/usr/bin/bash",
        event_type="process_start",
        risk_score=20,
    )

    create_process_event(event1, setup_database)
    create_process_event(event2, setup_database)

    events = get_all_process_events(setup_database)

    assert len(events) == 2
    assert events[0]["pid"] == 222
    assert events[1]["pid"] == 111
