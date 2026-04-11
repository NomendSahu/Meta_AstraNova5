"""
Multi-Dimensional Fraud Investigation Grader

Scoring rubric:
  - Classification accuracy   (35%)  with partial credit for related fraud types
  - Risk assessment            (20%)  with adjacent-level scoring
  - Recommended action         (15%)  with partial credit for severity-appropriate actions
  - Evidence quality           (20%)  based on relevant tools used and evidence chain
  - Investigation efficiency   (10%)  fewer steps for same quality = higher score

All scores are deterministic and reproducible.
Final score is strictly clamped to (0.01, 0.09) per the validator requirement.
"""

from models import (
    Action, FRAUD_TYPE_SIMILARITY, RISK_LEVELS, RECOMMENDED_ACTIONS,
    MIN_REWARD, MAX_REWARD
)
from typing import Dict, Any, List, Optional


# ============================================================================
# Score Utilities
# ============================================================================

def safe_clamp(value: float) -> float:
    """Clamp to (MIN_REWARD, MAX_REWARD)."""
    try:
        v = float(value)
    except (ValueError, TypeError):
        return 0.05
    if v != v:
        return 0.05
    v = max(MIN_REWARD, min(MAX_REWARD, v))
    if v <= 0.0:
        v = MIN_REWARD
    if v >= 1.0:
        v = MAX_REWARD
    return round(v, 4)


# ============================================================================
# Dimension 1: Classification Accuracy (35%)
# ============================================================================

def score_classification(predicted: Optional[str], actual: str) -> float:
    """Score fraud type classification with partial credit.
    
    - Exact match: 1.0
    - Similar fraud type (from similarity map): 0.5
    - Same broad category: 0.25
    - Wrong: 0.0
    """
    if not predicted:
        return 0.0
    
    predicted = predicted.lower().strip()
    actual = actual.lower().strip()
    
    if predicted == actual:
        return 1.0
    
    # Check similarity map
    similar = FRAUD_TYPE_SIMILARITY.get(actual, [])
    if predicted in similar:
        return 0.5
    
    # Check if predicted is any known fraud type (at least tried)
    from models import FRAUD_TYPES
    if predicted in FRAUD_TYPES:
        return 0.15
    
    return 0.0


# ============================================================================
# Dimension 2: Risk Assessment (20%)
# ============================================================================

def score_risk_level(predicted: Optional[str], actual: str) -> float:
    """Score risk level with adjacent-level partial credit.
    
    - Exact match: 1.0
    - Off by 1 level: 0.5
    - Off by 2 levels: 0.2
    - Wrong/missing: 0.0
    """
    if not predicted:
        return 0.0
    
    predicted = predicted.lower().strip()
    actual = actual.lower().strip()
    
    if predicted == actual:
        return 1.0
    
    try:
        pred_idx = RISK_LEVELS.index(predicted)
        actual_idx = RISK_LEVELS.index(actual)
        distance = abs(pred_idx - actual_idx)
        
        if distance == 1:
            return 0.5
        elif distance == 2:
            return 0.2
        else:
            return 0.05
    except ValueError:
        return 0.0


# ============================================================================
# Dimension 3: Recommended Action (15%)
# ============================================================================

def score_recommended_action(predicted: Optional[str], actual: str) -> float:
    """Score recommended action with severity-appropriate partial credit."""
    if not predicted:
        return 0.0
    
    predicted = predicted.lower().strip()
    actual = actual.lower().strip()
    
    if predicted == actual:
        return 1.0
    
    # Severity grouping for partial credit
    severity_groups = {
        "low": ["monitor"],
        "medium": ["alert_bank", "block_phone"],
        "high": ["freeze_account", "report_cybercrime"],
        "critical": ["seize_assets", "arrest_warrant"]
    }
    
    pred_group = None
    actual_group = None
    for group, actions in severity_groups.items():
        if predicted in actions:
            pred_group = group
        if actual in actions:
            actual_group = group
    
    if pred_group and actual_group:
        if pred_group == actual_group:
            return 0.7  # Same severity group
        group_order = ["low", "medium", "high", "critical"]
        try:
            distance = abs(group_order.index(pred_group) - group_order.index(actual_group))
            if distance == 1:
                return 0.35
            elif distance == 2:
                return 0.15
        except ValueError:
            pass
    
    return 0.05


# ============================================================================
# Dimension 4: Evidence Quality (20%)
# ============================================================================

def score_evidence_quality(
    tools_used: List[str],
    relevant_tools: List[str],
    red_herring_tools: List[str] = None
) -> float:
    """Score evidence gathering quality.
    
    Rewards:
    - Using relevant tools: +0.2 each (up to 1.0)
    - Avoiding red herring tools: +0.1 bonus
    - Using irrelevant tools: -0.1 each
    
    Penalizes:
    - Not using any relevant tools: 0.1
    - Using only red herring tools: 0.05
    """
    if not tools_used:
        return 0.1  # No investigation at all
    
    red_herring_tools = red_herring_tools or []
    
    relevant_used = [t for t in tools_used if t in relevant_tools]
    irrelevant_used = [t for t in tools_used if t not in relevant_tools and t not in red_herring_tools]
    red_herrings_used = [t for t in tools_used if t in red_herring_tools]
    
    score = 0.0
    
    # Reward for relevant tools
    if relevant_tools:
        coverage = len(relevant_used) / len(relevant_tools)
        score += coverage * 0.7
    
    # Bonus for not falling for red herrings
    if red_herring_tools and not red_herrings_used:
        score += 0.15
    elif red_herrings_used:
        score -= 0.1 * len(red_herrings_used)
    
    # Penalty for irrelevant tools
    score -= 0.05 * len(irrelevant_used)
    
    # Bonus for comprehensive investigation (used 3+ relevant tools)
    if len(relevant_used) >= 3:
        score += 0.15
    
    return max(0.05, min(1.0, score))


# ============================================================================
# Dimension 5: Investigation Efficiency (10%)
# ============================================================================

def score_efficiency(steps_taken: int, min_steps: int, max_steps: int) -> float:
    """Score investigation efficiency.
    
    Optimal = min_steps, worst = max_steps.
    """
    if steps_taken <= min_steps:
        return 1.0
    elif steps_taken >= max_steps:
        return 0.2
    else:
        range_size = max(max_steps - min_steps, 1)
        return max(0.2, 1.0 - 0.8 * (steps_taken - min_steps) / range_size)


# ============================================================================
# Combined Grader
# ============================================================================

def grade_final_decision(
    action: Action,
    ground_truth: Dict[str, Any],
    tools_used: List[str] = None,
    steps_taken: int = 1,
    evidence_collected: List[Dict] = None
) -> float:
    """Multi-dimensional grading with weighted combination.
    
    Weights:
      classification: 0.35
      risk_level:     0.20
      action:         0.15
      evidence:       0.20
      efficiency:     0.10
    
    Returns: float strictly in (MIN_REWARD, MAX_REWARD)
    """
    tools_used = tools_used or []
    
    # Dimension scores
    cls_score = score_classification(
        action.fraud_type, 
        ground_truth.get("fraud_type", "")
    )
    
    risk_score = score_risk_level(
        action.risk_level, 
        ground_truth.get("risk_level", "")
    )
    
    action_score = score_recommended_action(
        action.recommended_action, 
        ground_truth.get("recommended_action", "")
    )
    
    evidence_score = score_evidence_quality(
        tools_used,
        ground_truth.get("relevant_tools", []),
        ground_truth.get("red_herring_tools", [])
    )
    
    min_steps = ground_truth.get("min_optimal_steps", 2)
    max_steps_for_task = ground_truth.get("max_steps", 10)
    eff_score = score_efficiency(steps_taken, min_steps, max_steps_for_task)
    
    # Weighted combination
    raw_score = (
        0.35 * cls_score +
        0.20 * risk_score +
        0.15 * action_score +
        0.20 * evidence_score +
        0.10 * eff_score
    )
    
    # Clamp to safe range
    return safe_clamp(raw_score)


def grade_tool_step(
    tool_name: str,
    relevant_tools: List[str],
    tools_already_used: List[str],
    red_herring_tools: List[str] = None
) -> float:
    """Grade a single tool usage step.
    
    Returns reward strictly in (MIN_REWARD, MAX_REWARD).
    """
    red_herring_tools = red_herring_tools or []
    
    # Redundant tool usage
    if tool_name in tools_already_used:
        return MIN_REWARD  # 0.01 - minimal reward for redundancy
    
    # Relevant tool
    if tool_name in relevant_tools:
        # Higher reward for tools used earlier (information gain)
        relevant_remaining = [t for t in relevant_tools if t not in tools_already_used]
        if len(relevant_remaining) > 0:
            return safe_clamp(0.07)  # Good investigation step
        return safe_clamp(0.05)
    
    # Red herring
    if tool_name in red_herring_tools:
        return safe_clamp(0.02)  # Low reward for falling for red herring
    
    # Irrelevant but valid tool
    return safe_clamp(0.03)  # Some reward for trying
