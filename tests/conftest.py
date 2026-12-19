
import json
import uuid
from pathlib import Path
from datetime import datetime, timezone

import pytest
from app.database import create_tables, save_execution, save_bugs


def pytest_configure(config):
    config.api_sentinel_failures = []
    create_tables()


def suggest_severity(failure_reason):
    if "ConnectionError" in failure_reason or "Timeout" in failure_reason:
        return "High"

    if "AssertionError" in failure_reason:
        return "Medium"

    return "Low"


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:

        details = dict(item.user_properties)
        failure_reason = str(report.longreprtext)

        failure = {
            "bug_id": "BUG-" + uuid.uuid4().hex[:8].upper(),
            "test_name": item.name,
            "test_id": item.nodeid,
            "endpoint": details.get("endpoint", "Not provided"),
            "expected_status": details.get("expected_status"),
            "actual_status": details.get("actual_status"),
            "status": "FAILED",
            "severity": suggest_severity(failure_reason),
            "failure_reason": failure_reason,
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "review_status": "Needs manual review"
        }

        item.config.api_sentinel_failures.append(failure)


def pytest_sessionfinish(session, exitstatus):
    project_folder = Path(__file__).resolve().parent.parent
    reports_folder = project_folder / "reports"

    reports_folder.mkdir(exist_ok=True)

    report_file = reports_folder / "bug_reports.json"

    bugs = session.config.api_sentinel_failures

    with open(report_file, "w", encoding="utf-8") as file:
        json.dump(bugs, file, indent=4)

    total = session.testscollected
    failed = len(bugs)
    passed = max(0, total - failed)

    timestamp = datetime.now(timezone.utc).isoformat()

    save_execution(total, passed, failed, timestamp)
    save_bugs(bugs)