from agents.base import BaseAgent


class RiskAgent(BaseAgent):
    task = "Prioritise findings while preserving scanner severity. Keep AI-assessed priority separate from scanner severity and identify missing context."
