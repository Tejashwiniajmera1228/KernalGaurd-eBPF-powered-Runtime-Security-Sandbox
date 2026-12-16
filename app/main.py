
from fastapi import FastAPI
from datetime import datetime, timezone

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
