import json
from pathlib import Path

REPORT = Path("/app/report.json")


def test_report_exists():
    """Success Criterion 2: Create the output file at /app/report.json."""
    assert REPORT.exists(), "report.json was not created"


def test_valid_json():
    """Success Criterion 3: The output must be valid JSON."""
    data = json.loads(REPORT.read_text())
    assert isinstance(data, dict)


def test_total_requests():
    """Success Criterion 4: Include total_requests containing the total number of requests."""
    data = json.loads(REPORT.read_text())
    assert data["total_requests"] == 6


def test_unique_ips():
    """Success Criterion 5: Include unique_ips containing the number of unique client IP addresses."""
    data = json.loads(REPORT.read_text())
    assert data["unique_ips"] == 3


def test_top_path():
    """Success Criterion 6: Include top_path containing the most frequently requested URL path."""
    data = json.loads(REPORT.read_text())
    assert data["top_path"] == "/index.html"