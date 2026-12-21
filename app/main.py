
from fastapi import FastAPI, HTTPException
from datetime import datetime, timezone

from app.schemas import ProcessEvent
from app.crud import create_process_event, get_all_process_events
from app.process_monitor import get_running_processes

app = FastAPI(
    title="KernelGuard API",
    description="Backend API for the KernelGuard Runtime Security Sandbox",
    version="1.0.0"
)


@app.get("/")
def root():
    return {
        "project": "KernelGuard",
        "message": "Runtime Security Sandbox API is running",
        "status": "online"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "project": "KernelGuard",
        "timestamp": datetime.now(timezone.utc).isoformat()
    }


@app.post("/events", status_code=201)
def create_event(event: ProcessEvent):
    try:
        event_id = create_process_event(event)

        return {
            "message": "Process event created successfully",
            "event_id": event_id,
            "process_name": event.process_name
        }

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Failed to save process event: {str(error)}"
        )

@app.get("/events")
def retrieve_events():
    try:
        events = get_all_process_events()

        return {
            "total_events": len(events),
            "events": events
        }

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Failed to retrieve process events: {str(error)}"
        )
@app.get("/processes")
def retrieve_running_processes():
    try:
        processes = get_running_processes()

        return {
            "total_processes": len(processes),
            "processes": processes
        }

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Failed to retrieve running processes: {str(error)}"
        )



