from integrations.deterministic_gate import evaluate_release


def test_missing_retest_blocks():
    result = evaluate_release({"tests_passed": True, "retest_passed": False, "human_approval": True, "critical_findings": 0, "high_findings": 0, "confirmed_secrets": 0})
    assert not result["allow"]
    assert "Security retest has not passed" in result["blockers"]


def test_high_finding_blocks():
    result = evaluate_release({"tests_passed": True, "retest_passed": True, "human_approval": True, "critical_findings": 0, "high_findings": 1, "confirmed_secrets": 0})
    assert not result["allow"]


def test_complete_evidence_allows():
    result = evaluate_release({"tests_passed": True, "retest_passed": True, "human_approval": True, "critical_findings": 0, "high_findings": 0, "confirmed_secrets": 0})
    assert result["allow"]
