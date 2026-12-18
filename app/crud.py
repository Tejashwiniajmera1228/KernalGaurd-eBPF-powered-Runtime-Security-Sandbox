
from app.database import get_connection
from app.schemas import ProcessEvent


def create_process_event(event: ProcessEvent, db_path=None):
    """Save a process event to the database."""

    with get_connection(db_path) as connection:
        cursor = connection.execute(
            """
            INSERT INTO process_events (
                pid, ppid, process_name, executable_path,
                event_type, timestamp, risk_score
            )
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (
                event.pid,
                event.ppid,
                event.process_name,
                event.executable_path,
                event.event_type,
                event.timestamp.isoformat(),
                event.risk_score,
            ),
        )

        connection.commit()
        return cursor.lastrowid


def get_all_process_events(db_path=None):
    """Retrieve all process events from the database."""

    with get_connection(db_path) as connection:
        rows = connection.execute(
            """
            SELECT * FROM process_events
            ORDER BY id DESC
            """
        ).fetchall()

        return [dict(row) for row in rows]

        