from langgraph.graph import END, START, StateGraph

from agents.ai_security_agent import AISecurityAgent
from agents.architecture_agent import ArchitectureAgent
from agents.cloud_security_agent import CloudSecurityAgent
from agents.code_review_agent import CodeReviewAgent
from agents.dependency_agent import DependencyAgent
from agents.governance_agent import GovernanceAgent
from agents.remediation_agent import RemediationAgent
from agents.reporting_agent import ReportingAgent
from agents.requirements_agent import RequirementsAgent
from agents.risk_agent import RiskAgent
from agents.threat_model_agent import ThreatModelAgent
from agents.validation_agent import ValidationAgent
from orchestrator.state import PlatformState


def build_workflow(client=None):
    agents = {
        "req": RequirementsAgent(client), "threat": ThreatModelAgent(client),
        "arch": ArchitectureAgent(client), "code": CodeReviewAgent(client),
        "dep": DependencyAgent(client), "cloud": CloudSecurityAgent(client),
        "ai": AISecurityAgent(client), "risk": RiskAgent(client),
        "rem": RemediationAgent(client), "val": ValidationAgent(client),
        "gov": GovernanceAgent(client), "report": ReportingAgent(client),
    }

    def make_node(agent_key, payload_fn, output_key):
        def run_node(state):
            return {output_key: agents[agent_key].run(payload_fn(state))}
        return run_node

    graph = StateGraph(PlatformState)
    graph.add_node("requirements", make_node("req", lambda s: {"requirements": s.get("requirements", "")}, "requirements_analysis"))
    graph.add_node("threat", make_node("threat", lambda s: {"requirements": s.get("requirements", ""), "architecture": s.get("architecture", ""), "ai_system_context": s.get("ai_system_context", "")}, "threat_model"))
    graph.add_node("architecture", make_node("arch", lambda s: {"architecture": s.get("architecture", ""), "requirements": s.get("requirements", "")}, "architecture_review"))
    graph.add_node("code", make_node("code", lambda s: {"findings": s.get("findings", []), "source_summary": s.get("source_summary", "")}, "code_review"))
    graph.add_node("dependency", make_node("dep", lambda s: {"findings": [f for f in s.get("findings", []) if str(f.get("category", "")).upper() in ("SCA", "DEPENDENCY")]}, "dependency_review"))
    graph.add_node("cloud", make_node("cloud", lambda s: {"cloud_context": s.get("cloud_context", "")}, "cloud_review"))
    graph.add_node("ai", make_node("ai", lambda s: {"ai_system_context": s.get("ai_system_context", "")}, "ai_security_review"))
    graph.add_node("risk", make_node("risk", lambda s: {"findings": s.get("findings", [])}, "risk_assessment"))
    graph.add_node("remediation", make_node("rem", lambda s: {"findings": s.get("findings", []), "risk_assessment": s.get("risk_assessment", {})}, "remediation_plan"))
    graph.add_node("validation", make_node("val", lambda s: {"findings": s.get("findings", []), "remediation_plan": s.get("remediation_plan", {})}, "validation_plan"))
    graph.add_node("governance", make_node("gov", lambda s: {"findings": s.get("findings", []), "human_approval": False, "deployment_allowed": False}, "governance"))

    def report_node(state):
        keys = ["requirements_analysis", "threat_model", "architecture_review", "code_review", "dependency_review", "cloud_review", "ai_security_review", "risk_assessment", "remediation_plan", "validation_plan", "governance"]
        payload = {"project": state.get("project_name", "AI-DevSecOps"), "finding_count": len(state.get("findings", [])), **{key: state.get(key, {}) for key in keys}}
        return {"report": agents["report"].run(payload)}

    graph.add_node("report", report_node)
    chain = ["requirements", "threat", "architecture", "code", "dependency", "cloud", "ai", "risk", "remediation", "validation", "governance", "report"]
    graph.add_edge(START, chain[0])
    for current, following in zip(chain, chain[1:]):
        graph.add_edge(current, following)
    graph.add_edge(chain[-1], END)
    return graph.compile()
