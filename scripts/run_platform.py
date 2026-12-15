import argparse
import json
from pathlib import Path

from integrations.finding_loader import load_findings
from integrations.normalise_summary import deterministic_summary
from orchestrator.workflow import build_workflow


def main():
    parser = argparse.ArgumentParser(description="Run the AI-Driven DevSecOps agent workflow.")
    parser.add_argument("--findings", required=True)
    parser.add_argument("--output", required=True)
    parser.add_argument("--project", default="AI-DevSecOps")
    parser.add_argument("--requirements", default="")
    parser.add_argument("--architecture", default="")
    parser.add_argument("--source-summary", default="")
    parser.add_argument("--cloud-context", default="")
    parser.add_argument("--ai-system-context", default="")
    args = parser.parse_args()

    findings = load_findings(args.findings)
    result = build_workflow().invoke({
        "project_name": args.project,
        "findings": findings,
        "requirements": args.requirements,
        "architecture": args.architecture,
        "source_summary": args.source_summary,
        "cloud_context": args.cloud_context,
        "ai_system_context": args.ai_system_context,
    })
    output = {
        "project": args.project,
        "deterministic_summary": deterministic_summary(findings),
        "workflow": result,
        "release_status": "BLOCKED",
        "release_status_reason": "AI analysis does not constitute retest, human approval or release authorisation.",
    }
    destination = Path(args.output)
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(json.dumps(output, indent=2), encoding="utf-8")
    print(f"Findings: {len(findings)}")
    print(f"Report: {destination}")
    print("Release status: BLOCKED")


if __name__ == "__main__":
    main()
