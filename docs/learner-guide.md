# Learner Guide

## Intended audience

Security architects, application security engineers, DevSecOps engineers, cloud security practitioners, developers and AI security learners.

## Learning outcomes

- Understand Secure SDLC and shift-left security.
- Integrate SAST, SCA and secrets scanning into CI.
- Interpret and normalise scanner findings.
- Build specialised agents and orchestrate them with LangGraph.
- Connect a local LLM through Ollama.
- Apply STRIDE threat modelling and contextual risk assessment.
- Design human-in-the-loop remediation.
- Distinguish recommendations from independent validation evidence.
- Understand deterministic gates and policy-as-code.
- Identify LLM, RAG and agentic AI security risks.

## Suggested practical labs

1. Scan an intentionally vulnerable application with Semgrep.
2. Identify vulnerable dependencies with Trivy.
3. Detect synthetic secret markers with Gitleaks.
4. Convert scanner reports into a common JSON schema.
5. Run the LangGraph agent workflow against normalised findings.
6. Compare agent analysis with human-reviewed expected results.
7. Prioritise findings using exposure and asset criticality.
8. Prepare a remediation proposal and record human approval.
9. Retest a controlled fix using deterministic scanners and tests.
10. Evaluate pass and block cases with the deterministic gate and OPA.
11. Test an LLM application for prompt injection using safe synthetic inputs.
12. Produce a traceable governance report.

## Learner questions

- Why should an AI agent not be the sole authority for production release?
- How can overlapping scanner findings be correlated without losing evidence?
- What evidence is required to close a vulnerability?
- What should happen when a mandatory scanner is unavailable?
- What is the difference between a policy decision and an enforced control?
- How can an AI agent's tool permissions be constrained?
- How should AI remediation quality be evaluated?

Use only authorised labs and synthetic data.
