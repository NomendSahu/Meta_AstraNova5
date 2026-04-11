"""

MAX_REWARD = 0.09 per step, episode sum < 1.0.
"""

import math
from typing import List, Tuple
from models import MIN_REWARD, MAX_REWARD


def ensure_score_bounds(value: float) -> float:
    """Ensures a score is strictly within (MIN_REWARD, MAX_REWARD)."""
    try:
        v = float(value)
    except (ValueError, TypeError):
        return 0.05
    if v != v:  # NaN
        return 0.05
    if math.isinf(v):
        return MAX_REWARD if v > 0 else MIN_REWARD
    v = max(MIN_REWARD, min(MAX_REWARD, v))
    if v <= 0.0:
        return MIN_REWARD
    if v >= 1.0:
        return MAX_REWARD
    return round(v, 4)


def validate_episode_rewards(rewards: List[float]) -> Tuple[List[float], bool]:
    """Validate and clamp all episode rewards.
    
    Ensures:
    - Each reward in (MIN_REWARD, MAX_REWARD)
    - Total sum < 1.0
    """
    safe_rewards = [ensure_score_bounds(r) for r in rewards]
    
    total = sum(safe_rewards)
    if total >= 0.95:  # Leave margin
        # Scale down proportionally
        scale = 0.90 / total
        safe_rewards = [ensure_score_bounds(r * scale) for r in safe_rewards]
    
    all_valid = all(0.0 < r < 1.0 for r in safe_rewards)
    return safe_rewards, all_valid


def validate_info_dict(info: dict) -> dict:
    """Validate all score fields in info dict."""
    safe_info = dict(info)
    score_fields = ['final_episodic_reward', 'base_score', 'cumulative_reward',
                    'episode_return', 'grader_score']
    for field in score_fields:
        if field in safe_info:
            try:
                val = safe_info[field]
                if isinstance(val, (int, float)):
                    safe_info[field] = ensure_score_bounds(val)
            except Exception:
                pass
    return safe_info


def safe_format_reward(value: float) -> str:
    """Format reward to 2 decimal places, never '0.00' or '1.00'."""
    clamped = ensure_score_bounds(value)
    formatted = f"{clamped:.2f}"
    if formatted == "0.00":
        return "0.01"
    if formatted == "1.00":
        return "0.09"
    return formatted
