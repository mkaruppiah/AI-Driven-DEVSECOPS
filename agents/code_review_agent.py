from agents.base import BaseAgent


class CodeReviewAgent(BaseAgent):
    task = "Explain supplied SAST findings with evidence and secure coding guidance. Do not claim fixes without retest."
