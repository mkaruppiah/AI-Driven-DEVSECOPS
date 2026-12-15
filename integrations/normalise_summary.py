from collections import Counter


def deterministic_summary(findings):
    return {
        "total_findings": len(findings),
        "severity_counts": dict(
            Counter(str(item.get("severity", "UNKNOWN")).upper() for item in findings)
        ),
        "category_counts": dict(
            Counter(str(item.get("category", "UNKNOWN")).upper() for item in findings)
        ),
        "scanner_severities_preserved": True,
    }
