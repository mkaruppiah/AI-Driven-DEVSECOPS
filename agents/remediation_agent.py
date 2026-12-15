from agents.base import BaseAgent


class RemediationAgent(BaseAgent):
    task = "Propose minimal reviewable fixes, prerequisites, rollback, tests and residual risks. Do not modify files."
