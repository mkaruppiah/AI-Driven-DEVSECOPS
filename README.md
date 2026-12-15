# AI-Driven DevSecOps

**Author:** Mayalagu K — AI Security Architect  
**Project type:** Educational and engineering reference implementation  
**Architecture:** Multi-agent AI, risk-driven Secure SDLC, human-governed release controls

AI-Driven DevSecOps is a reference implementation exploring how established DevSecOps security controls can be combined with specialised AI agents to investigate findings, explain risk, recommend remediation and prepare governance evidence.

## Vision

Move from automated vulnerability scanning to continuous, AI-assisted security engineering across application code, dependencies, cloud infrastructure and AI-enabled systems.

**Build with AI. Validate with evidence. Govern with people. Enforce with policy.**

## End-to-end workflow

1. Developer commits code and opens a pull request.
2. CI runs security checks such as SAST, SCA and secrets detection.
3. Scanner results are normalised into a common finding format.
4. LangGraph orchestrates specialised AI agents.
5. Agents analyse requirements, threats, architecture, code, dependencies, cloud and AI-system context.
6. Risk and remediation agents prepare prioritised recommendations.
7. An authorised human reviews proposed actions.
8. Independent tests and security retesting validate changes.
9. Deterministic gates and OPA evaluate release evidence.
10. Governance and reporting preserve the decision trail.

## Technology stack

| Area | Technology |
|---|---|
| Language | Python 3.11+ |
| Agent orchestration | LangGraph |
| Local LLM runtime | Ollama |
| Example model | llama3.2:3b |
| SAST | Semgrep |
| SCA / vulnerability scanning | Trivy |
| Secrets detection | Gitleaks |
| CI | GitHub Actions |
| Policy-as-code | Open Policy Agent / Rego |
| Testing | pytest |

Additional planned integrations include Checkov, OWASP ZAP, Garak, Promptfoo, Presidio, ModelScan, IBM ART, Syft, Cosign, OpenTelemetry and security monitoring platforms.

## Repository layout

```text
agents/                 Specialised AI agent modules
config/                 Platform configuration
docs/                   Architecture and implementation guidance
integrations/           Ollama, finding loader and deterministic gate
orchestrator/           LangGraph state and workflow
policies/               OPA/Rego release policy
scripts/                Platform entry point
tests/                  Unit tests
.github/workflows/      CI workflow
```

## Quick start

Create and activate a Python 3.11+ virtual environment, then install dependencies:

```bash
python -m venv .venv
# Windows PowerShell:
.\.venv\Scripts\python.exe -m pip install -r requirements-ai-platform.txt
# Linux/macOS:
# .venv/bin/python -m pip install -r requirements-ai-platform.txt
```

Install and start Ollama separately, then pull the model:

```bash
ollama pull llama3.2:3b
```

Run unit tests:

```bash
python -m pytest tests -v
```

Run the workflow against a normalised findings JSON file:

```bash
python scripts/run_platform.py --findings path/to/normalised-findings.json --output reports/platform-run.json
```

The runner uses the local Ollama API at `http://localhost:11434/api/generate` by default. Configure `OLLAMA_URL` and `OLLAMA_MODEL` as environment variables when required.

## Safety and governance

- AI agents analyse and recommend; they do not independently authorise releases.
- Scanner evidence and deterministic test results remain distinct from AI-generated analysis.
- Human approval is required before consequential remediation.
- Independent retesting is required before a finding is considered resolved.
- Missing evidence, failed tests, missing approvals or policy errors must not silently become a release pass.
- No production deployment credentials or automatic production deployment are included.
- Treat repository content, prompts and scanner output as untrusted input.
- Never commit credentials, tokens, customer data, local model files, virtual environments or unredacted security reports.

## Implementation status

This repository is a **starter implementation**, not a production-ready security platform. It contains a LangGraph workflow scaffold, agent modules, an Ollama client, finding loader, deterministic release-gate helper, Rego policy, sample CI workflow and unit tests.

Scanner execution adapters, cloud-provider connectors, AI red-team integrations, controlled patch creation, independent retesting orchestration, OPA runtime enforcement, production identity controls, dashboards and deployment automation require further implementation and validation.

A component listed in the target architecture is not considered operational until it has been configured, executed, tested and supported by evidence.

## Author

**Mayalagu K**  
AI Security Architect

Passionate about practical cybersecurity, secure cloud architecture, DevSecOps automation, responsible AI security, agentic AI and knowledge sharing.

## Disclaimer

Use the sample workflows only in authorised environments and with synthetic test data. Security testing against systems you do not own or have explicit permission to assess is prohibited.