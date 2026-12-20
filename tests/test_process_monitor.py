from app.process_monitor import get_running_processes


def test_get_running_processes_returns_list():
    processes = get_running_processes()

    assert isinstance(processes, list)


def test_process_information_contains_required_fields():
    processes = get_running_processes()

    if processes:
        process = processes[0]

        required_fields = [
            "pid",
            "ppid",
            "process_name",
            "executable_path",
            "username",
            "status"
        ]

        for field in required_fields:
            assert field in process


def test_process_ids_are_positive():
    processes = get_running_processes()

    for process in processes:
        assert process["pid"] > 0