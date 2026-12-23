def calculate_risk_score(process):
    """
    Calculate a basic risk score for a process.
    Score ranges from 0 to 100.
    """

    risk_score = 0

    process_name = (process.get("process_name") or "").lower()
    executable_path = (process.get("executable_path") or "").lower()
    username = (process.get("username") or "").lower()

    # Rule 1: Executable running from temporary directories
    suspicious_locations = [
        "/tmp/",
        "/var/tmp/",
        "/dev/shm/"
    ]

    if any(location in executable_path for location in suspicious_locations):
        risk_score += 40

    # Rule 2: Missing executable path
    if not executable_path:
        risk_score += 10

    # Rule 3: Suspicious process names (basic examples only)
    suspicious_names = [
        "nc",
        "netcat",
        "ncat"
    ]

    if process_name in suspicious_names:
        risk_score += 30

    # Rule 4: Process running with root privileges
    if username == "root":
        risk_score += 10

    return min(risk_score, 100)
def get_risk_level(risk_score):
    """Classify a process based on its risk score."""

    if risk_score < 30:
        return "Low"
    elif risk_score < 60:
        return "Medium"
    else:
        return "High"