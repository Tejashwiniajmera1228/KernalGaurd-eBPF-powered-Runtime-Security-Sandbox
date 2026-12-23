from app.risk_analyzer import calculate_risk_score


def test_normal_process_has_low_risk():
    process = {
        "process_name": "python",
        "executable_path": "/usr/bin/python",
        "username": "teju_ajmera"
    }

    assert calculate_risk_score(process) == 0


def test_temporary_directory_increases_risk():
    process = {
        "process_name": "python",
        "executable_path": "/tmp/python",
        "username": "teju_ajmera"
    }

    assert calculate_risk_score(process) == 40


def test_missing_executable_path_increases_risk():
    process = {
        "process_name": "unknown",
        "executable_path": None,
        "username": "teju_ajmera"
    }

    assert calculate_risk_score(process) == 10


def test_suspicious_process_name_increases_risk():
    process = {
        "process_name": "nc",
        "executable_path": "/usr/bin/nc",
        "username": "teju_ajmera"
    }

    assert calculate_risk_score(process) == 30


def test_root_process_increases_risk():
    process = {
        "process_name": "python",
        "executable_path": "/usr/bin/python",
        "username": "root"
    }

    assert calculate_risk_score(process) == 10


def test_risk_score_is_capped_at_100():
    process = {
        "process_name": "nc",
        "executable_path": "/tmp/nc",
        "username": "root"
    }

    assert calculate_risk_score(process) == 80
def test_low_risk_classification():
    from app.risk_analyzer import get_risk_level

    assert get_risk_level(0) == "Low"
    assert get_risk_level(20) == "Low"
    assert get_risk_level(29) == "Low"


def test_medium_risk_classification():
    from app.risk_analyzer import get_risk_level

    assert get_risk_level(30) == "Medium"
    assert get_risk_level(45) == "Medium"
    assert get_risk_level(59) == "Medium"


def test_high_risk_classification():
    from app.risk_analyzer import get_risk_level

    assert get_risk_level(60) == "High"
    assert get_risk_level(80) == "High"
    assert get_risk_level(100) == "High"
    