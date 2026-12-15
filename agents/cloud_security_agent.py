from agents.base import BaseAgent


class CloudSecurityAgent(BaseAgent):
    task = "Review supplied cloud evidence for identity, network, logging, encryption and posture gaps. State missing provider context."
