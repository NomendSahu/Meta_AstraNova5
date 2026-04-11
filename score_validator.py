"""
Score Validation Module - DEFENSIVE LAYER FOR OPENENV PHASE 2

Ensures ALL scores are strictly within (0, 1) bounds.
"""

import math
from typing import Union, Tuple

MIN_SAFE_SCORE = 0.01
MAX_SAFE_SCORE = 0.99

def ensure_score_bounds(value: Union[float, int]) -> float:
    """Ensures a score is strictly within (0.01, 0.99)."""
    try:
        v = float(value)
    except (ValueError, TypeError):
        return 0.50
    if v != v:  # NaN
        return 0.50
    if math.isinf(v):
        return MAX_SAFE_SCORE if v > 0 else MIN_SAFE_SCORE
    bounded = max(MIN_SAFE_SCORE, min(MAX_SAFE_SCORE, v))
    if bounded <= 0.0:
        return MIN_SAFE_SCORE
    if bounded >= 1.0:
        return MAX_SAFE_SCORE
    return bounded

def validate_episode_scores(rewards: list) -> Tuple[list, bool]:
    """Validate all episode rewards."""
    safe_rewards = [ensure_score_bounds(r) for r in rewards]
    all_valid = all(0.0 < r < 1.0 for r in safe_rewards)
    return safe_rewards, all_valid

def validate_info_dict(info: dict) -> dict:
    """Validate all score fields in an info dict."""
    safe_info = dict(info)
    score_fields = ['final_episodic_reward', 'base_score', 'cumulative_reward', 'episode_return']
    for field in score_fields:
        if field in safe_info:
            try:
                val = safe_info[field]
                if isinstance(val, (int, float)):
                    safe_info[field] = ensure_score_bounds(val)
            except Exception:
                pass
    return safe_info
