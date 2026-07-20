import json
from pathlib import Path

def test_total_requests():
    report = json.loads(Path("/app/report.json").read_text())
    assert "total_requests" in report
    assert isinstance(report["total_requests"], int)

def test_unique_ips():
    report = json.loads(Path("/app/report.json").read_text())
    assert "unique_ips" in report
    assert isinstance(report["unique_ips"], int)

def test_top_path():
    report = json.loads(Path("/app/report.json").read_text())
    assert "top_path" in report
    assert isinstance(report["top_path"], str)