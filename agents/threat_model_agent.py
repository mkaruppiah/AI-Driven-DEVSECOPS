from agents.base import BaseAgent


class ThreatModelAgent(BaseAgent):
    task = "Perform STRIDE threat analysis using only supplied architecture and system context. Label assumptions."
