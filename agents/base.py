from integrations.ollama_client import OllamaClient


class BaseAgent:
    """Base class for bounded, evidence-aware security analysis agents."""

    task = "Review the supplied security data and provide evidence-based observations."

    def __init__(self, client=None):
        self.client = client or OllamaClient()

    def run(self, payload):
        if not payload or not any(payload.values()):
            return {
                "summary": "Insufficient input",
                "observations": [],
                "recommendations": [],
                "limitations": ["No relevant input supplied"],
            }
        try:
            return self.client.generate_json(self.task, payload)
        except Exception as exc:
            return {
                "summary": "AI analysis unavailable; deterministic evidence retained",
                "observations": [],
                "recommendations": [],
                "limitations": [f"{type(exc).__name__}: {exc}"],
            }
