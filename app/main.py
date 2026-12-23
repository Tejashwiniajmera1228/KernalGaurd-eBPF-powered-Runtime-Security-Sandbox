
from fastapi import FastAPI, HTTPException
from datetime import datetime, timezone

from app.schemas import ProcessEvent
from app.crud import create_process_event, get_all_process_events
from app.process_monitor import get_running_processes
from app.risk_analyzer import calculate_risk_score, get_risk_level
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

        for event in events:
            event["risk_level"] = get_risk_level(event["risk_score"])

        return {
            "total_events": len(events),
            "events": events
        }

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Failed to retrieve process events: {str(error)}"
        )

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
@app.post("/processes/scan")
def scan_and_store_processes():
    try:
        processes = get_running_processes()

        saved_event_ids = []

        for process in processes:
            risk_score = calculate_risk_score(process)
            risk_level = get_risk_level(risk_score)

            event = ProcessEvent(
                pid=process["pid"],
                ppid=process["ppid"],
                process_name=process["process_name"] or "unknown",
                executable_path=process["executable_path"] or "unknown",
                event_type="process_detected",
                risk_score=risk_score
            )

            event_id = create_process_event(event)
            saved_event_ids.append(event_id)

        return {
            "message": "Processes scanned and stored successfully",
            "total_processes_detected": len(processes),
            "total_events_saved": len(saved_event_ids),
            "event_ids": saved_event_ids
        }

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Failed to scan and store processes: {str(error)}"
        )