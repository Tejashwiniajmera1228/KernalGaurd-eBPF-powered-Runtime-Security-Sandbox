
import pytest
from pydantic import ValidationError

from app.schemas import ProcessEvent


def test_valid_process_event():
    event = ProcessEvent(
        pid=1234,
        ppid=100,
        process_name="python",
        executable_path="/usr/bin/python",
        event_type="process_start",
        risk_score=25,
    )

    assert event.pid == 1234
    assert event.process_name == "python"
    assert event.risk_score == 25
    assert event.timestamp is not None


def test_default_risk_score():
    event = ProcessEvent(
        pid=1234,
        ppid=100,
        process_name="python",
        executable_path="/usr/bin/python",
        event_type="process_start",
    )

    assert event.risk_score == 0


def test_invalid_pid():
    with pytest.raises(ValidationError):
        ProcessEvent(
            pid=-1,
            ppid=100,
            process_name="python",
            executable_path="/usr/bin/python",
            event_type="process_start",
        )


def test_invalid_risk_score():
    with pytest.raises(ValidationError):
        ProcessEvent(
            pid=1234,
            ppid=100,
            process_name="python",
            executable_path="/usr/bin/python",
            event_type="process_start",
            risk_score=150,
        )
