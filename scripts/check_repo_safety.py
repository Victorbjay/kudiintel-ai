"""Block secrets and partner customer data from entering the repository.

Usage: python scripts/check_repo_safety.py [--staged]

Catches risky file types, known secret formats and Nigerian or Kenyan phone
numbers. It cannot recognise a customer by name, so review data by eye too.
"""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import PurePosixPath

FIXTURES = "apps/api/tests/fixtures/"
KEY_SUFFIXES = {".pem", ".key", ".p12", ".pfx"}
DATA_SUFFIXES = {".csv", ".tsv", ".xls", ".xlsx", ".db", ".sqlite", ".parquet", ".dump"}

SECRET_PATTERNS = {
    "Google API key": re.compile(r"AIza[0-9A-Za-z_-]{35}"),
    "GitHub token": re.compile(r"gh[pousr]_[0-9A-Za-z]{36}"),
    "private key": re.compile(r"-----BEGIN (?:[A-Z]+ )?PRIVATE KEY-----"),
    "secret value": re.compile(
        r"^(?:export )?(?:GEMINI_API_KEY|GOOGLE_PLACES_API_KEY|JWT_SECRET)="
        r"(?![\"']?(?:your-|change-me|<|\$|[\"']?$))\S+"
    ),
}
PHONE_PATTERN = re.compile(
    r"(?<![\w.])(?:"
    r"(?:\+?234[ -]?|0)[789][01]\d[ -]?\d{3}[ -]?\d{4}"
    r"|\+?254[ -]?[17]\d{2}[ -]?\d{3}[ -]?\d{3}"
    r")(?!\w)"
)


def check_path(path: str) -> str | None:
    """Return why a file must not be tracked, or None if its name is fine."""
    pure = PurePosixPath(path)
    name = pure.name.lower()
    if name == ".env" or (name.startswith(".env.") and name != ".env.example"):
        return "environment file"
    if pure.suffix.lower() in KEY_SUFFIXES:
        return "key file"
    if path.startswith("data/private/"):
        return "private partner data"
    if pure.suffix.lower() in DATA_SUFFIXES and not path.startswith(FIXTURES):
        return "data file outside synthetic fixtures"
    return None


def check_content(path: str, text: str) -> list[str]:
    """Return findings as 'path:line: rule'. Matched values are never echoed."""
    findings = []
    for number, line in enumerate(text.splitlines(), start=1):
        for rule, pattern in SECRET_PATTERNS.items():
            if pattern.search(line):
                findings.append(f"{path}:{number}: {rule}")
        if not path.startswith(FIXTURES) and PHONE_PATTERN.search(line):
            findings.append(f"{path}:{number}: phone number")
    return findings


def git(*args: str) -> bytes:
    return subprocess.run(["git", *args], check=True, capture_output=True).stdout


def scan(staged: bool) -> list[str]:
    if staged:
        listing = git("diff", "--cached", "--name-only", "--diff-filter=ACMR", "-z")
    else:
        listing = git("ls-files", "-z")

    findings = []
    for path in filter(None, listing.decode("utf-8").split("\0")):
        reason = check_path(path)
        if reason:
            findings.append(f"{path}: {reason}")
            continue
        # Read from the index so the check sees exactly what would be committed.
        blob = git("show", f":{path}")
        if b"\0" not in blob:
            findings.extend(check_content(path, blob.decode("utf-8", errors="replace")))
    return findings


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--staged", action="store_true", help="check staged files only")
    findings = scan(parser.parse_args().staged)
    if not findings:
        print("Repository safety check passed.")
        return 0
    print("Repository safety check failed:", *findings, sep="\n  ")
    return 1


if __name__ == "__main__":
    sys.exit(main())
