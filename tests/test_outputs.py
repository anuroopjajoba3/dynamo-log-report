"""Verifier for dynamo/log-report.

Each test maps 1:1 to a numbered success criterion in instruction.md.
Expected values are derived from the fixed environment/access.log baked
into the image (6 request lines, 3 distinct IPs, /index.html requested
3 times — the unique maximum).
"""

import json
from pathlib import Path

REPORT = Path("/app/report.json")

EXPECTED_KEYS = {"total_requests", "unique_ips", "top_path"}
EXPECTED_TOTAL_REQUESTS = 6
EXPECTED_UNIQUE_IPS = 3
EXPECTED_TOP_PATH = "/index.html"


def _load_report():
    assert REPORT.exists(), "no /app/report.json found"
    with REPORT.open() as f:
        return json.load(f)


def test_report_is_json_object_with_exact_keys():
    """Criterion 1: /app/report.json parses as a single JSON object with
    exactly the keys total_requests, unique_ips, and top_path."""
    report = _load_report()
    assert isinstance(report, dict), f"report must be a JSON object, got {type(report).__name__}"
    assert set(report.keys()) == EXPECTED_KEYS, (
        f"report keys must be exactly {sorted(EXPECTED_KEYS)}, got {sorted(report.keys())}"
    )


def test_total_requests():
    """Criterion 2: total_requests equals the number of request lines
    in /app/access.log."""
    report = _load_report()
    assert report.get("total_requests") == EXPECTED_TOTAL_REQUESTS, (
        f"total_requests: expected {EXPECTED_TOTAL_REQUESTS}, got {report.get('total_requests')!r}"
    )


def test_unique_ips():
    """Criterion 3: unique_ips equals the number of distinct client IP
    addresses in the log."""
    report = _load_report()
    assert report.get("unique_ips") == EXPECTED_UNIQUE_IPS, (
        f"unique_ips: expected {EXPECTED_UNIQUE_IPS}, got {report.get('unique_ips')!r}"
    )


def test_top_path():
    """Criterion 4: top_path equals the most frequently requested path
    in the log."""
    report = _load_report()
    assert report.get("top_path") == EXPECTED_TOP_PATH, (
        f"top_path: expected {EXPECTED_TOP_PATH!r}, got {report.get('top_path')!r}"
    )
