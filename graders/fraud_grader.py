from models import Action
from typing import Dict, Any


def safe_clamp(value: float) -> float:
    """Clamp a value to strictly within (0.01, 0.99)."""
    try:
        v = float(value)
    except (ValueError, TypeError):
        return 0.50
    if v != v:  # NaN
        return 0.50
    v = max(0.01, min(0.99, v))
    if v <= 0.0:
        v = 0.01
    if v >= 1.0:
        v = 0.99
    return v


def grade_final_decision(action: Action, ground_truth: Dict[str, str]) -> float:
    """
    Grades the agent's final decision.
    Returns a score strictly within (0.01, 0.89).
    The remaining margin is used for network detection bonuses in env.py.
    """
    score = 0.0
    
    if action.fraud_type == ground_truth.get('fraud_type'):
        score += 0.35
    if action.risk_level == ground_truth.get('risk_level'):
        score += 0.25
    if action.recommended_action == ground_truth.get('recommended_action'):
        score += 0.19
    
    # Ensure score is strictly between 0 and 1 (not including boundaries)
    # Even with all correct: 0.35 + 0.25 + 0.19 = 0.79 (safely < 1.0)
    # With none correct: 0.0 -> clamped to 0.01
    bounded = safe_clamp(score)
    return bounded
