import psutil


def get_running_processes():
    """Collect information about currently running processes."""

    processes = []

    for process in psutil.process_iter(
        ["pid", "ppid", "name", "exe", "username", "status"]
    ):
        try:
            process_info = process.info

            processes.append({
                "pid": process_info["pid"],
                "ppid": process_info["ppid"],
                "process_name": process_info["name"],
                "executable_path": process_info["exe"],
                "username": process_info["username"],
                "status": process_info["status"]
            })

        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue

    return processes