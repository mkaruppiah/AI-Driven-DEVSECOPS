# End-to-End Architecture

## Target workflow

Developer and source repository -> CI/CD -> security scanners -> finding normalisation -> LangGraph orchestration -> specialised agents -> risk assessment -> remediation proposal -> human approval -> controlled change -> independent retesting -> deterministic gate -> OPA policy evaluation -> protected release decision -> monitoring and governance.

## Security scanning layer

- SAST: Semgrep
- SCA and filesystem/image vulnerability scanning: Trivy
- Secrets: Gitleaks
- Planned IaC: Checkov
- Planned DAST/API: OWASP ZAP
- Planned AI testing: Garak and Promptfoo
- Planned model/PII checks: ModelScan and Presidio

## Agent layer

The current scaffold includes twelve specialised agents: requirements, threat model, architecture, code review, dependency, cloud security, AI security, risk, remediation, validation, governance and reporting.

LangGraph coordinates their state and execution. Ollama provides local model inference.

## Trust boundaries

1. Repository content, scanner output and user-supplied architecture are untrusted data.
2. Agents have no production deployment credentials.
3. Recommendations are not applied automatically.
4. Human approval is required for consequential remediation.
5. Independent deterministic tests validate changes.
6. The release gate blocks when mandatory evidence is missing or failed.

## Target versus current implementation

This repository currently contains a starter workflow, agent modules, Ollama client, finding loader, deterministic gate, Rego policy and basic tests. The full scanner adapters, cloud integrations, patch/PR automation, independent retesting orchestration, OPA invocation and runtime monitoring remain roadmap work.
