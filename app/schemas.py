from datetime import datetime, timezone

from pydantic import BaseModel, Field


class ProcessEvent(BaseModel):
    """Schema representing a process activity or security event."""

    pid: int = Field(gt=0, description="Process ID")
    ppid: int = Field(ge=0, description="Parent process ID")

    process_name: str = Field(min_length=1)
    executable_path: str = Field(min_length=1)

    event_type: str = Field(min_length=1)

    timestamp: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc)
    )

    risk_score: int = Field(default=0, ge=0, le=100)
