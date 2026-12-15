# Tools and Technologies

| Domain | Tool | Role | Status in this repository |
|---|---|---|---|
| Language | Python 3.11+ | Core implementation | Used |
| Agent orchestration | LangGraph | Stateful multi-agent workflow | Used |
| Local model runtime | Ollama | Local LLM inference | Client included |
| Example model | llama3.2:3b | Local model | Configured default |
| SAST | Semgrep | Static code analysis | Planned CI integration |
| SCA / vulnerability scanning | Trivy | Dependency and image scanning | Planned adapter |
| Secrets | Gitleaks | Secret detection | Planned adapter |
| IaC | Checkov | Infrastructure configuration scanning | Planned |
| DAST/API | OWASP ZAP | Dynamic application and API testing | Planned |
| AI red teaming | Garak / Promptfoo | LLM application testing | Planned |
| PII | Microsoft Presidio | Sensitive data detection/redaction | Planned |
| Model artefacts | ModelScan | ML artefact scanning | Planned |
| Adversarial ML | IBM ART | Robustness evaluation | Planned |
| SBOM | Syft | Software bill of materials | Planned |
| Signing | Cosign | Artefact signing and verification | Planned |
| Policy-as-code | OPA / Rego | Release policy evaluation | Policy file included; runtime integration pending |
| CI | GitHub Actions | Build and test automation | Workflow included |
| Tests | pytest | Unit testing | Tests included |
| Observability | OpenTelemetry / Langfuse / Phoenix | Traces and model observability | Planned |

Tool presence in a table does not imply that an integration is operational. Verify tool versions, configuration, execution and evidence in the target environment.
