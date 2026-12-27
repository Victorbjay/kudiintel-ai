import importlib.util
from pathlib import Path

import pytest

SCRIPT = Path(__file__).resolve().parents[3] / "scripts" / "check_repo_safety.py"
spec = importlib.util.spec_from_file_location("check_repo_safety", SCRIPT)
safety = importlib.util.module_from_spec(spec)
spec.loader.exec_module(safety)

# Synthetic values are assembled at runtime so this file passes its own check.
FAKE_GOOGLE_KEY = "AIza" + "x" * 35
FAKE_NG_PHONE = "0803" + "0000000"
FAKE_KE_PHONE = "+254" + "700000000"


@pytest.mark.parametrize(
    "path",
    [".env", "apps/api/.env.local", "certs/server.pem", "data/private/a.txt", "leads.csv"],
)
def test_blocks_risky_paths(path: str) -> None:
    assert safety.check_path(path)


@pytest.mark.parametrize(
    "path", [".env.example", "apps/api/tests/fixtures/customers.csv", "README.md"]
)
def test_allows_safe_paths(path: str) -> None:
    assert safety.check_path(path) is None


@pytest.mark.parametrize(
    "line",
    [FAKE_GOOGLE_KEY, "JWT_SECRET=" + "s3cr3tvalue", FAKE_NG_PHONE, FAKE_KE_PHONE],
)
def test_flags_sensitive_content_without_echoing_it(line: str) -> None:
    findings = safety.check_content("notes.md", line)

    assert findings
    assert line not in " ".join(findings)


@pytest.mark.parametrize(
    "line",
    [
        "GEMINI_API_KEY=your-gemini-api-key",
        "JWT_SECRET=change-me-to-a-long-random-secret",
        "Deadline: 2027-03-23 12:55 UTC",
    ],
)
def test_ignores_placeholders_and_dates(line: str) -> None:
    assert safety.check_content(".env.example", line) == []
