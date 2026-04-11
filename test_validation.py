"""
Comprehensive validation test for OpenEnv Phase 1 and Phase 2 compliance.
Tests ALL 6 tasks, grader dimensions, reward bounds, API endpoints, and output format.
"""
import sys
import os
import re
import json
import io
from contextlib import redirect_stdout

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from models import Reward, Action, Observation, MIN_REWARD, MAX_REWARD, INVESTIGATION_TOOLS
from env import CyberCrimeInvestigatorEnv
from graders.fraud_grader import (
    grade_final_decision, grade_tool_step,
    score_classification, score_risk_level, score_recommended_action,
    score_evidence_quality, score_efficiency
)
from score_validator import ensure_score_bounds, validate_episode_rewards, safe_format_reward
from tasks import easy_task, easy_task_2, medium_task, medium_task_2, hard_task, hard_task_2

PASS = 0
FAIL = 0

def check(desc, cond):
    global PASS, FAIL
    if cond:
        PASS += 1
    else:
        FAIL += 1
        print(f"  *** FAIL: {desc}")

# ============================================================================
# Test 1: Score Bounds
# ============================================================================

def test_score_bounds():
    print("\n=== Test: Score Bounds ===")
    for val in [0.0, 1.0, -1.0, 2.0, 0.5, float('nan'), float('inf'), float('-inf')]:
        r = ensure_score_bounds(val)
        check(f"ensure_score_bounds({val}) in (0,1): {r}", 0 < r < 1)

# ============================================================================
# Test 2: Reward Model
# ============================================================================

def test_reward_model():
    print("\n=== Test: Reward Model ===")
    for val in [0.0, 1.0, -5.0, 0.5, 0.09, 0.001, float('nan')]:
        r = Reward(value=val, reason="test")
        check(f"Reward({val}).value={r.value} in ({MIN_REWARD},{MAX_REWARD})", MIN_REWARD <= r.value <= MAX_REWARD)

# ============================================================================
# Test 3: Grader Dimensions
# ============================================================================

def test_grader_dimensions():
    print("\n=== Test: Grader Dimensions ===")
    
    # Classification
    check("Exact match=1.0", score_classification("phishing", "phishing") == 1.0)
    check("Similar=0.5", score_classification("vishing", "phishing") == 0.5)
    check("Valid but wrong=0.15", score_classification("otp_fraud", "phishing") == 0.15)
    check("None=0.0", score_classification(None, "phishing") == 0.0)
    
    # Risk level
    check("Risk exact=1.0", score_risk_level("high", "high") == 1.0)
    check("Risk off-1=0.5", score_risk_level("medium", "high") == 0.5)
    check("Risk off-2=0.2", score_risk_level("low", "high") == 0.2)
    
    # Action
    check("Action exact=1.0", score_recommended_action("freeze_account", "freeze_account") == 1.0)
    check("Action same group=0.7", score_recommended_action("report_cybercrime", "freeze_account") == 0.7)
    
    # Evidence quality
    s = score_evidence_quality(["a", "b"], ["a", "b", "c"], [])
    check(f"Evidence quality ({s}) > 0", s > 0)
    
    # Efficiency
    check("Optimal efficiency=1.0", score_efficiency(2, 2, 10) == 1.0)
    check("Max steps=0.2", score_efficiency(10, 2, 10) == 0.2)

# ============================================================================
# Test 4: Combined Grader
# ============================================================================

def test_combined_grader():
    print("\n=== Test: Combined Grader ===")
    
    # Perfect answer
    action = Action(action_type="final", fraud_type="phishing", risk_level="high", recommended_action="freeze_account")
    gt = {"fraud_type": "phishing", "risk_level": "high", "recommended_action": "freeze_account",
          "relevant_tools": ["domain_whois", "trace_transaction"], "red_herring_tools": [], "min_optimal_steps": 3, "max_steps": 10}
    score = grade_final_decision(action, gt, ["domain_whois", "trace_transaction"], 4)
    check(f"Perfect answer score ({score}) in bounds", MIN_REWARD <= score <= MAX_REWARD)
    
    # Wrong answer
    action2 = Action(action_type="final", fraud_type="wrong", risk_level="wrong", recommended_action="wrong")
    score2 = grade_final_decision(action2, gt, [], 1)
    check(f"Wrong answer score ({score2}) in bounds", MIN_REWARD <= score2 <= MAX_REWARD)
    check(f"Wrong < Perfect", score2 < score)

# ============================================================================
# Test 5: Tool Step Grading
# ============================================================================

def test_tool_grading():
    print("\n=== Test: Tool Step Grading ===")
    relevant = ["domain_whois", "trace_transaction"]
    
    r1 = grade_tool_step("domain_whois", relevant, [], [])
    check(f"Relevant tool ({r1}) in bounds", MIN_REWARD <= r1 <= MAX_REWARD)
    
    r2 = grade_tool_step("domain_whois", relevant, ["domain_whois"], [])
    check(f"Redundant tool ({r2}) = MIN", r2 == MIN_REWARD)
    
    r3 = grade_tool_step("ip_geolocation", relevant, [], ["ip_geolocation"])
    check(f"Red herring ({r3}) low", r3 <= 0.03)

# ============================================================================
# Test 6: All 6 Tasks - Full Episode
# ============================================================================

def test_all_tasks():
    print("\n=== Test: All 6 Tasks ===")
    
    all_tasks = [
        (easy_task.task, "easy_phishing"),
        (easy_task_2.task, "easy_vishing"),
        (medium_task.task, "medium_otp"),
        (medium_task_2.task, "medium_sim_swap"),
        (hard_task.task, "hard_investment"),
        (hard_task_2.task, "hard_crypto"),
    ]
    
    for task_data, label in all_tasks:
        env = CyberCrimeInvestigatorEnv()
        obs, info = env.reset(task=task_data, randomize=False)
        check(f"{label}: reset OK", obs is not None)
        
        rewards = []
        gt = task_data["ground_truth"]
        
        # Use relevant tools
        for tool in gt.get("relevant_tools", [])[:3]:
            action = Action(action_type="tool", tool_name=tool)
            obs, reward, term, trunc, info = env.step(action)
            rewards.append(reward.value)
            check(f"{label}: tool reward ({reward.value}) in bounds", MIN_REWARD <= reward.value <= MAX_REWARD)
            if term or trunc:
                break
        
        if not (term or trunc):
            action = Action(action_type="final", fraud_type=gt["fraud_type"],
                          risk_level=gt["risk_level"], recommended_action=gt["recommended_action"])
            obs, reward, term, trunc, info = env.step(action)
            rewards.append(reward.value)
            check(f"{label}: final reward ({reward.value}) in bounds", MIN_REWARD <= reward.value <= MAX_REWARD)
        
        total = sum(rewards)
        check(f"{label}: episode total ({total:.4f}) < 1.0", total < 1.0)
        check(f"{label}: episode total ({total:.4f}) > 0", total > 0)

# ============================================================================
# Test 7: Output Format
# ============================================================================

def test_output_format():
    print("\n=== Test: Output Format ===")
    from inference import emit_start, emit_step, emit_end
    
    # Test [END] with various reward combinations
    test_cases = [
        [0.07, 0.07, 0.07, 0.09],
        [0.01],
        [0.09, 0.09, 0.09, 0.09, 0.09, 0.09, 0.09, 0.09, 0.09, 0.09],
        [0.03, 0.04, 0.05],
        [0.01, 0.01, 0.01, 0.01, 0.01],
    ]
    
    for i, rewards in enumerate(test_cases):
        f = io.StringIO()
        with redirect_stdout(f):
            emit_end(True, len(rewards), rewards)
        output = f.getvalue().strip()
        
        check(f"Case {i}: starts with [END]", output.startswith("[END]"))
        check(f"Case {i}: has score=", "score=" in output)
        
        score_match = re.search(r'score=([0-9.]+)', output)
        if score_match:
            sv = float(score_match.group(1))
            check(f"Case {i}: score ({sv}) > 0", sv > 0)
            check(f"Case {i}: score ({sv}) < 1", sv < 1)
        
        rewards_match = re.search(r'rewards=([0-9.,]+)', output)
        if rewards_match:
            rvs = [float(r) for r in rewards_match.group(1).split(",")]
            for j, rv in enumerate(rvs):
                check(f"Case {i} reward[{j}] ({rv}) valid", 0 < rv < 1)
            total = sum(rvs)
            check(f"Case {i}: sum ({total:.4f}) < 1.0", total < 1.0)

# ============================================================================
# Test 8: Evidence Chain Mechanics
# ============================================================================

def test_evidence_chains():
    print("\n=== Test: Evidence Chains ===")
    
    env = CyberCrimeInvestigatorEnv()
    obs, _ = env.reset(task=easy_task.task, randomize=False)
    
    initial_leads = len(obs.available_leads)
    check("Initial leads > 0", initial_leads > 0)
    
    action = Action(action_type="tool", tool_name="domain_whois")
    obs, _, _, _, _ = env.step(action)
    
    check("Evidence collected after tool", len(obs.evidence_collected) > 0)
    check("Tool results populated", "domain_whois" in obs.tool_results)
    check("New leads from evidence chain", len(obs.available_leads) > initial_leads)

# ============================================================================
# Test 9: Contradiction Detection
# ============================================================================

def test_contradictions():
    print("\n=== Test: Contradictions ===")
    
    env = CyberCrimeInvestigatorEnv()
    obs, _ = env.reset(task=hard_task.task, randomize=False)
    
    # Use domain_whois which has contradictions in hard task
    action = Action(action_type="tool", tool_name="domain_whois")
    obs, _, _, _, _ = env.step(action)
    
    check("Contradictions detected in hard task", len(obs.contradictions_found) > 0)

# ============================================================================
# Test 10: Determinism
# ============================================================================

def test_determinism():
    print("\n=== Test: Grader Determinism ===")
    
    action = Action(action_type="final", fraud_type="phishing", risk_level="high", recommended_action="freeze_account")
    gt = easy_task.task["ground_truth"]
    
    scores = [grade_final_decision(action, gt, ["domain_whois"], 3) for _ in range(10)]
    check("Grader is deterministic (10 runs same result)", len(set(scores)) == 1)

# ============================================================================
# Main
# ============================================================================

if __name__ == "__main__":
    print("=" * 60)
    print("OpenEnv Phase 1 & 2 Comprehensive Validation")
    print("=" * 60)
    
    test_score_bounds()
    test_reward_model()
    test_grader_dimensions()
    test_combined_grader()
    test_tool_grading()
    test_all_tasks()
    test_output_format()
    test_evidence_chains()
    test_contradictions()
    test_determinism()
    
    print(f"\n{'=' * 60}")
    print(f"RESULTS: {PASS} passed, {FAIL} failed")
    print(f"{'=' * 60}")
    
    if FAIL > 0:
        print("\nFIX ISSUES BEFORE SUBMITTING!")
        sys.exit(1)
    else:
        print("\nALL PASSED - Ready for submission!")
        sys.exit(0)
