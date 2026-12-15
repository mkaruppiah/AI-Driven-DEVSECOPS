import json
from pathlib import Path

REQUIRED = ("finding_id", "source", "category", "title", "severity", "status")


def load_findings(path):
    source = Path(path)
    if not source.exists():
        raise FileNotFoundError(f"Findings file not found: {source}")
    data = json.loads(source.read_text(encoding="utf-8-sig"))
    findings = data.get("findings")
    if not isinstance(findings, list):
        raise ValueError("Input JSON must contain a 'findings' array")
    for index, finding in enumerate(findings):
        if not isinstance(finding, dict):
            raise ValueError(f"Finding {index} must be a JSON object")
        missing = [key for key in REQUIRED if key not in finding]
        if missing:
            raise ValueError(f"Finding {index} missing keys: {missing}")
    return findings
