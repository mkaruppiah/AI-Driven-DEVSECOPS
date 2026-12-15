from typing import Any, TypedDict


class PlatformState(TypedDict, total=False):
    project_name: str
    requirements: str
    architecture: str
    source_summary: str
    cloud_context: str
    ai_system_context: str
    findings: list[dict[str, Any]]
    requirements_analysis: dict[str, Any]
    threat_model: dict[str, Any]
    architecture_review: dict[str, Any]
    code_review: dict[str, Any]
    dependency_review: dict[str, Any]
    cloud_review: dict[str, Any]
    ai_security_review: dict[str, Any]
    risk_assessment: dict[str, Any]
    remediation_plan: dict[str, Any]
    validation_plan: dict[str, Any]
    governance: dict[str, Any]
    report: dict[str, Any]
