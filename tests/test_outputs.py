import json
import re
from collections import Counter
from pathlib import Path


REPORT_PATH = Path("/app/report.json")
LOG_PATH = Path("/app/access.log")


def calculate_expected_report() -> dict[str, object]:
    total_requests = 0
    unique_ips: set[str] = set()
    path_counts: Counter[str] = Counter()

    for raw_line in LOG_PATH.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()

        if not line:
            continue

        total_requests += 1
        unique_ips.add(line.split()[0])

        match = re.search(
            r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) ',
            line,
        )

        if match:
            path_counts[match.group(1)] += 1

    return {
        "total_requests": total_requests,
        "unique_ips": len(unique_ips),
        "top_path": path_counts.most_common(1)[0][0],
    }


def test_success_criterion_1_report_format():
    """Success criterion 1: report.json is valid JSON with exactly the required fields and value types."""
    assert REPORT_PATH.exists(), "/app/report.json does not exist"

    report = json.loads(REPORT_PATH.read_text(encoding="utf-8"))

    assert isinstance(report, dict)
    assert set(report) == {
        "total_requests",
        "unique_ips",
        "top_path",
    }
    assert isinstance(report["total_requests"], int)
    assert isinstance(report["unique_ips"], int)
    assert isinstance(report["top_path"], str)


def test_success_criterion_2_request_and_ip_counts():
    """Success criterion 2: total_requests and unique_ips are correctly computed from /app/access.log."""
    report = json.loads(REPORT_PATH.read_text(encoding="utf-8"))
    expected = calculate_expected_report()

    assert report["total_requests"] == expected["total_requests"]
    assert report["unique_ips"] == expected["unique_ips"]


def test_success_criterion_3_top_path():
    """Success criterion 3: top_path is the most frequent path, with first appearance breaking ties."""
    report = json.loads(REPORT_PATH.read_text(encoding="utf-8"))
    expected = calculate_expected_report()

    assert report["top_path"] == expected["top_path"]