import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")

# Computed independently from environment/access.log (fixed fixture)
EXPECTED_TOTAL_REQUESTS = 6
EXPECTED_UNIQUE_IPS = 3
EXPECTED_TOP_PATH = "/index.html"


def _load_report():
    assert REPORT_PATH.exists(), "no report.json found at /app/report.json"
    with open(REPORT_PATH) as f:
        return json.load(f)


def test_report_exists_and_valid_json():
    """Verifies instruction.md criterion 1: /app/report.json exists and contains valid JSON."""
    assert REPORT_PATH.exists(), "no report.json found"
    _load_report()  # raises if not valid JSON


def test_total_requests():
    """Verifies instruction.md criterion 2: total_requests matches the actual line count."""
    report = _load_report()
    assert report.get("total_requests") == EXPECTED_TOTAL_REQUESTS, (
        f"expected total_requests={EXPECTED_TOTAL_REQUESTS}, got {report.get('total_requests')}"
    )


def test_unique_ips():
    """Verifies instruction.md criterion 3: unique_ips matches the actual distinct IP count."""
    report = _load_report()
    assert report.get("unique_ips") == EXPECTED_UNIQUE_IPS, (
        f"expected unique_ips={EXPECTED_UNIQUE_IPS}, got {report.get('unique_ips')}"
    )


def test_top_path():
    """Verifies instruction.md criterion 4: top_path matches the most frequently requested path."""
    report = _load_report()
    assert report.get("top_path") == EXPECTED_TOP_PATH, (
        f"expected top_path={EXPECTED_TOP_PATH!r}, got {report.get('top_path')!r}"
    )