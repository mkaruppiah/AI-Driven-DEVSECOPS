def evaluate_release(evidence, policy=None):
    policy = policy or {}
    blockers = []
    if evidence.get("tests_passed") is not True:
        blockers.append("Automated tests have not passed")
    if evidence.get("retest_passed") is not True:
        blockers.append("Security retest has not passed")
    if policy.get("require_human_approval", True) and evidence.get("human_approval") is not True:
        blockers.append("Human approval is missing")
    if policy.get("block_on_critical", True) and evidence.get("critical_findings", 0) > 0:
        blockers.append("Critical findings remain")
    if policy.get("block_on_high", True) and evidence.get("high_findings", 0) > 0:
        blockers.append("High findings remain")
    if policy.get("block_on_confirmed_secrets", True) and evidence.get("confirmed_secrets", 0) > 0:
        blockers.append("Confirmed secrets remain")
    return {"allow": not blockers, "blockers": blockers}
